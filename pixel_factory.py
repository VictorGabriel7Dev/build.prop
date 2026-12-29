#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ======================================================================
#  PIXEL PROP BUILDER  ::  Pixel build.prop archive
#  Flashstation client and build.prop reader over HTTP Range for Pixel factory images.
#
#  Copyright (C) 2026  VictorGabriel7Dev
#  SPDX-License-Identifier: GPL-3.0-or-later
#
#  Free software under the GNU GPL v3 or later: distribute a modified
#  version and you MUST offer its source under the same terms.
#
#  Site      : https://victorgabriel.dev
#  Source    : https://github.com/VictorGabriel7Dev/build.prop
#  GitHub    : @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
#  Telegram  : @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
#  Discord   : @VictorGabriel.dev https://discord.com/users/1481407654458036265
#  LinkedIn  : in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
#  Instagram : @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
#  WhatsApp  : @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
#  E-mail    : contato@victorgabriel.dev
# ======================================================================
"""Flashstation client + a read of a Pixel factory image's build.prop over HTTP Range.

The flashstation helpers (`list_builds`, `latest_build`) resolve the factory image URLs for the
beta/canary channels. The Range reader pulls build.prop out of a factory image without downloading
the whole ~4 GB zip, in seconds:

    factory.zip  ->  image-<build>.zip   (STORED inside, so its bytes are addressable)
                     |- system_dlkm.img  (~1 MB)  -> device identity + real fingerprint
                     '- system.img       (streamed, stops at the first match) -> security_patch, SDK

Both are EROFS and keep build.prop as plain text, so each member is inflated in memory and the stream
is dropped as soon as the properties appear, so nothing touches disk.

Note on fingerprints: ro.system.build.fingerprint in system.img is the generic system image's
(google/generic_system_google/generic:...). The device fingerprint (google/<product>/<device>:...)
lives in ro.product.build.fingerprint (product.img, expensive) and identically in
ro.system_dlkm.build.fingerprint (~1 MB, cheap), hence reading system_dlkm.
"""
import json
import re
import struct
import time
import urllib.request
import zlib

UA = "Mozilla/5.0 (X11; Linux x86_64) pixel_factory/1.0"
FLASH_HOME = "https://flash.android.com"
FLASH_API = "https://content-flashstation-pa.googleapis.com/v1/builds"


class FactoryError(RuntimeError):
    """Failure reading the factory. This is a library: it raises, it never calls sys.exit."""


def _noop(_msg):
    pass


# --------------------------------------------------------------------------- HTTP
def _http(url, headers=None, retries=4):
    """GET with retry. Returns the OPEN response (the caller reads and closes it)."""
    last_exc = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
            return urllib.request.urlopen(req, timeout=60)
        except Exception as exc:  # noqa: BLE001 - network failed, try again
            last_exc = exc
            time.sleep(2 * (attempt + 1))
    raise FactoryError(f"GET {url}: {last_exc}")


def _get_bytes(url, start=None, end=None, headers=None):
    headers = dict(headers or {})
    if start is not None:
        headers["Range"] = f"bytes={start}-" + ("" if end is None else str(end))
    with _http(url, headers) as resp:
        return resp.read()


def _content_length(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        if resp.headers.get("Accept-Ranges") != "bytes":
            raise FactoryError(f"server does not accept Range: {url}")
        return int(resp.headers["Content-Length"])


# --------------------------------------------------------------------------- flashstation API
def latest_build(product="comet_beta", track="canary"):
    """Newest build published for `product`. dict with build_id, name, url and track."""
    page = _http(FLASH_HOME).read().decode("utf-8", "replace")
    m = re.search(r"<body data-client-config=[^;]*;([^&\"]+)", page)
    if not m:
        raise FactoryError("could not read the flash.android.com API key")
    data = json.loads(_get_bytes(f"{FLASH_API}?product={product}&key={m.group(1)}",
                                  headers={"Referer": FLASH_HOME}))   # the API requires the Referer
    builds = data.get("flashstationBuild") or []
    if not builds:
        raise FactoryError(f"the API returned no build for product={product}")

    def serve(b):
        meta = b.get("previewMetadata") or {}
        if track == "canary":
            return bool(meta.get("canary"))
        if track == "beta":
            return not meta.get("canary")
        return True

    chosen = [b for b in builds if serve(b) and b.get("factoryImageDownloadUrl")]
    if not chosen:
        raise FactoryError(f"no build matches track={track} for product={product}")
    best = max(chosen, key=lambda b: int(b.get("buildId") or 0))
    return {"build_id": best["buildId"], "name": best.get("releaseCandidateName", ""),
            "url": best["factoryImageDownloadUrl"],
            "track": ((best.get("previewMetadata") or {}).get("releaseTrackVersionName") or track)}


# Asked when a product comes back empty, to tell a retired device from a source that stopped answering.
REFERENCE = ("comet_beta", "tegu_beta", "frankel_beta")


def list_builds(product="comet_beta"):
    """ALL builds served for `product` (beta AND canary), newest to oldest. Empty only when the source still
    serves other devices, otherwise an error: an empty answer must not read as "nothing new".
    List of dicts: build_id, name, url, track, canary. Used to assemble the corpus of the N most recent."""
    out = _served(product)
    if not out and not any(_served(p) for p in REFERENCE if p != product):
        raise FactoryError(f"the API returned no build for product={product} nor for any other device")
    return out


def _served(product):
    page = _http(FLASH_HOME).read().decode("utf-8", "replace")
    m = re.search(r"<body data-client-config=[^;]*;([^&\"]+)", page)
    if not m:
        raise FactoryError("could not read the flash.android.com API key")
    data = json.loads(_get_bytes(f"{FLASH_API}?product={product}&key={m.group(1)}",
                                  headers={"Referer": FLASH_HOME}))
    out = []
    for b in (data.get("flashstationBuild") or []):
        if not b.get("factoryImageDownloadUrl"):
            continue
        meta = b.get("previewMetadata") or {}
        out.append({"build_id": b["buildId"], "name": b.get("releaseCandidateName", ""),
                    "url": b["factoryImageDownloadUrl"],
                    "track": meta.get("releaseTrackVersionName") or ("canary" if meta.get("canary") else "beta"),
                    "canary": bool(meta.get("canary"))})
    out.sort(key=lambda x: int(x["build_id"] or 0), reverse=True)
    return out


# --------------------------------------------------------------------------- zip over HTTP
def _zip64_extra(extra, csz, usz, lho):
    """Replaces the 0xFFFFFFFF markers with the values from the zip64 extra field."""
    pos = 0
    while pos + 4 <= len(extra):
        hid, hsz = struct.unpack("<HH", extra[pos:pos + 4])
        if hid == 0x0001:
            blob, off = extra[pos + 4:pos + 4 + hsz], 0
            for name in ("usz", "csz", "lho"):
                if (name == "usz" and usz != 0xFFFFFFFF) or \
                   (name == "csz" and csz != 0xFFFFFFFF) or \
                   (name == "lho" and lho != 0xFFFFFFFF):
                    continue
                if off + 8 > len(blob):
                    break
                val = struct.unpack("<Q", blob[off:off + 8])[0]
                off += 8
                if name == "usz":
                    usz = val
                elif name == "csz":
                    csz = val
                else:
                    lho = val
        pos += 4 + hsz
    return csz, usz, lho


class RemoteZip:
    """Central directory of a zip served over HTTP, addressed from `base` (absolute offset)."""

    def __init__(self, url, base=0, size=None):
        self.url, self.base = url, base
        self.size = size if size is not None else _content_length(url)
        self.entries = self._read_central_directory()

    def _read_central_directory(self):
        tail_n = min(self.size, 66000)
        tail = _get_bytes(self.url, self.base + self.size - tail_n, self.base + self.size - 1)
        pos = tail.rfind(b"PK\x05\x06")
        if pos < 0:
            raise FactoryError(f"end of central directory not found in {self.url}")
        cd_size, cd_off = struct.unpack("<II", tail[pos + 12:pos + 20])
        loc = tail.rfind(b"PK\x06\x07")          # zip64, only when the zip needs it
        if loc >= 0:
            eocd64_off = struct.unpack("<Q", tail[loc + 8:loc + 16])[0]
            head = _get_bytes(self.url, self.base + eocd64_off, self.base + eocd64_off + 55)
            cd_size, cd_off = struct.unpack("<QQ", head[40:56])
        cd = _get_bytes(self.url, self.base + cd_off, self.base + cd_off + cd_size - 1)

        entries, pos = {}, 0
        while pos + 46 <= len(cd) and cd[pos:pos + 4] == b"PK\x01\x02":
            meth, csz, usz, nlen, elen, clen, lho = struct.unpack(
                "<H8xIIHHH8xI", cd[pos + 10:pos + 46])
            name = cd[pos + 46:pos + 46 + nlen].decode("utf-8", "replace")
            extra = cd[pos + 46 + nlen:pos + 46 + nlen + elen]
            if 0xFFFFFFFF in (csz, usz, lho):
                csz, usz, lho = _zip64_extra(extra, csz, usz, lho)
            entries[name] = {"method": meth, "csize": csz, "usize": usz, "lho": lho}
            pos += 46 + nlen + elen + clen
        if not entries:
            raise FactoryError(f"empty central directory in {self.url}")
        return entries

    def data_offset(self, name):
        """Absolute offset of the member's content (the local header carries its own sizes)."""
        e = self.entries[name]
        head = _get_bytes(self.url, self.base + e["lho"], self.base + e["lho"] + 29)
        if head[:4] != b"PK\x03\x04":
            raise FactoryError(f"broken local header in {name}")
        nlen, elen = struct.unpack("<HH", head[26:30])
        return self.base + e["lho"] + 30 + nlen + elen

    def scan_props(self, name, needle, window=65536, chunk=1 << 20, log=_noop):
        """Streams the member and returns the build.prop text around the 1st match."""
        e = self.entries[name]
        if e["method"] not in (0, 8):
            raise FactoryError(f"{name}: compression method {e['method']} not supported")
        start = self.data_offset(name)
        dec = zlib.decompressobj(-zlib.MAX_WBITS) if e["method"] == 8 else None
        read_n, buf = 0, b""
        with _http(self.url, {"Range": f"bytes={start}-{start + e['csize'] - 1}"}) as resp:
            while read_n < e["csize"]:
                block = resp.read(chunk)
                if not block:
                    break
                read_n += len(block)
                buf += dec.decompress(block) if dec else block
                hit = buf.find(needle)
                if hit < 0:
                    buf = buf[-(window + len(needle)):]      # keep a match that falls on the seam
                elif len(buf) - hit >= window:
                    log(f"    {name}: props found after {read_n / 1e6:.0f} MB")
                    return buf[max(0, hit - window):hit + window]
                else:
                    buf = buf[max(0, hit - window):]         # keep the context and read the rest
        hit = buf.find(needle)
        if hit >= 0:
            log(f"    {name}: props found after {read_n / 1e6:.0f} MB")
            return buf[max(0, hit - window):hit + window]
        raise FactoryError(f"{name}: '{needle.decode()}' not found after {read_n / 1e6:.0f} MB")


_PROP_LINE = re.compile(r"^[A-Za-z0-9_.\-]+=[^\x00-\x08\x0b-\x1f\x7f]*$")


def parse_props(blob, needle):
    """Props from the SINGLE build.prop that contains `needle` (the window may touch other files)."""
    lines = blob.decode("utf-8", "replace").splitlines()
    anchor = next((i for i, ln in enumerate(lines) if needle.decode() in ln), None)
    if anchor is None:
        return {}

    def is_prop(ln):
        return ln == "" or ln.startswith("#") or bool(_PROP_LINE.match(ln))

    first = anchor
    while first > 0 and is_prop(lines[first - 1]):
        first -= 1
    last = anchor
    while last + 1 < len(lines) and is_prop(lines[last + 1]):
        last += 1

    props = {}
    for line in lines[first:last + 1]:
        if line.startswith("ro.") and "=" in line:
            key, val = line.split("=", 1)
            props.setdefault(key.strip(), val.strip())
    return props


def parse_all_props(blob):
    """ALL the `ro.*=...` in the window (not just the contiguous block). For the monolithic build.prop
    of the system.img on Pixels without `system_dlkm` (P6/6a), where identity and version come in a single scan."""
    props = {}
    for line in blob.decode("utf-8", "replace").splitlines():
        if line.startswith("ro.") and "=" in line and _PROP_LINE.match(line):
            key, val = line.split("=", 1)
            props.setdefault(key.strip(), val.strip())
    return props


# the two cheapest images that answer the identity/version props, cheapest first
NEEDLE_DLKM = b"ro.product.system_dlkm.brand="
NEEDLE_SYSTEM = b"ro.build.version.security_patch="


def collect_props(factory_url, log=_noop):
    """Props from the two cheapest images in the factory. dict `ro.*` -> value."""
    log(f"  factory (Range, no download): {factory_url}")
    outer = RemoteZip(factory_url)
    inner_name = next((n for n in outer.entries if re.search(r"/image-.*\.zip$", n)), None)
    if not inner_name:
        raise FactoryError("image-*.zip not found inside the factory")
    if outer.entries[inner_name]["method"] != 0:
        raise FactoryError(f"{inner_name} is compressed, cannot be addressed by Range")
    inner = RemoteZip(factory_url, base=outer.data_offset(inner_name),
                        size=outer.entries[inner_name]["csize"])

    props = {}
    if "system_dlkm.img" in inner.entries:
        # Pixel 8+: identity + FINGERPRINT + UUID in system_dlkm (~1 MB), the rest in system.img
        props.update(parse_props(inner.scan_props("system_dlkm.img", NEEDLE_DLKM,
                                                    window=8192, log=log), NEEDLE_DLKM))
        props.update(parse_props(inner.scan_props("system.img", NEEDLE_SYSTEM, log=log),
                                 NEEDLE_SYSTEM))
    else:
        # Pixel 6/6a (no system_dlkm): the system.img is 640MB deflate (unfeasible). The SAME official
        # factory carries everything in 2 small members: vendor_dlkm (~17MB: REAL fingerprint + identity
        # + versions/uuid/id) and vendor (security_patch + board + first_api_level).
        props.update(parse_all_props(inner.scan_props("vendor_dlkm.img",
                     b"ro.vendor_dlkm.build.fingerprint=", window=131072, log=log)))
        props.update(parse_all_props(inner.scan_props("vendor.img",
                     b"ro.vendor.build.security_patch=", window=131072, log=log)))
    return props


def as_build_prop(props):
    """Serializes the props into a `key=value` text, to archive in the usual format.

    Fills ro.product.build.fingerprint from ro.system_dlkm.build.fingerprint when missing: they are
    the same value, and it is the key consumers look for first.
    """
    props = dict(props)
    fp = props.get("ro.system_dlkm.build.fingerprint")
    if fp and not props.get("ro.product.build.fingerprint"):
        props["ro.product.build.fingerprint"] = fp
    header = ("# generated by pixel_factory.py (read over HTTP Range, the factory was NOT downloaded)\n"
           "# source: system_dlkm.img + system.img from the flashstation factory\n")
    return header + "".join(f"{k}={v}\n" for k, v in sorted(props.items()))


como_build_prop = as_build_prop   # former name, kept for existing callers

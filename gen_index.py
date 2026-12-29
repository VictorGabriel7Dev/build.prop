#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ======================================================================
#  PIXEL PROP BUILDER  ::  Pixel build.prop archive
#  Build index.json from the Pixel build.prop files in this repository.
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
"""Emit index.json: one small manifest of every device, its channels and, per channel, the latest
.prop plus a short list of recent builds, so a consumer fetches a single file instead of listing
and sorting the tree.

All values come straight from the build.prop files (Google's OTA data), except the digest of the key
that verifies the model's vbmeta, read from <codename>/vbmeta_public_key.sha256. Channel is read from the
file name: <codename>_<inc>.prop = release, <codename>_beta_<inc> = beta, <codename>_canary_<inc> =
canary. Per channel, `builds` lists the most recent entries (newest first, capped at
KEEP_PER_CHANNEL) and `latest` points at builds[0]. `archive` lists the incrementals of the older
builds, so device + incremental resolves the channel of every .prop kept here. Each channel entry
also carries `source`, the pipeline that produced the committed corpus (additive, consumers
ignore it if unknown).

This is THE single index generator. Run standalone (`python3 gen_index.py . [--source seed|ci] [--check]`)
or import `build_index()` so other tooling never keeps a second copy of this logic.
"""
import json, os, re, sys, pathlib, datetime

# How many recent builds to advertise per channel. The corpus keeps more on disk; this caps only
# what the manifest lists, so index.json stays small while still exposing earlier profiles.
KEEP_PER_CHANNEL = 8
# A complete build has 300+ properties, an early partial extraction has fewer than this.
MIN_FULL = 250
# Partitions every Pixel has. A build without one of these fingerprints lost a whole image, whatever its count.
PARTITIONS = ("system", "system_ext", "product", "vendor", "vendor_dlkm")


def parse(txt):
    return dict(l.split("=", 1) for l in txt.splitlines() if "=" in l and not l.startswith("#"))


def incomplete(props):
    """Why a set of properties is not a complete build, "" when it is."""
    lost = [p for p in PARTITIONS if not props.get(f"ro.{p}.build.fingerprint")]
    if lost:
        return "no " + ", ".join(lost)
    return "" if len(props) >= MIN_FULL else f"only {len(props)} properties"


def prop(txt, *keys):
    for k in keys:
        m = re.search(rf"^{re.escape(k)}=(.*)$", txt, re.M)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return None


def vbmeta_key(devdir):
    """The recorded vbmeta public key digest of a model, None when it has none yet."""
    f = devdir / "vbmeta_public_key.sha256"
    if not f.exists():
        return None
    v = f.read_text().strip()
    if not re.fullmatch(r"[0-9a-f]{64}", v):
        raise SystemExit(f"{f}: not a SHA-256 digest")
    return v


def check_contract(out):
    """What shell consumers rely on, checked before anything is written: device + incremental names one
    build in one channel, incrementals are digit strings, and no text needs an escaped quote."""
    for cn, d in out["devices"].items():
        seen = {}
        for ch, c in d["channels"].items():
            for inc in [b["incremental"] for b in c["builds"]] + c.get("archive", []):
                if not (isinstance(inc, str) and inc.isdigit()):
                    raise SystemExit(f"{cn}/{ch}: incremental {inc!r} is not a digit string")
                if inc in seen:
                    raise SystemExit(f"{cn}: build {inc} is listed twice ({seen[inc]} and {ch})")
                seen[inc] = ch
    text = json.dumps(out, indent=2, ensure_ascii=False) + "\n"
    if "\\" in text:
        raise SystemExit("index.json would contain an escaped character")
    return text


def build_index(root=".", source="seed", check=False):
    """Scan <root>/<codename>/*.prop, write <root>/index.json, return the manifest dict.
    `source` tags every channel entry with the pipeline that produced the committed corpus: "ci"
    for the GitHub Actions workflow, "seed" for a run outside it. Additive field, readers that do
    not know it simply skip it. With `check` nothing is written: it fails when a partial .prop has no
    complete copy, a device has no vbmeta key digest or index.json does not match the files."""
    root = pathlib.Path(root)
    devices = {}
    for f in sorted(root.glob("*/*.prop")):
        if f.parent.name in ("payload_dumper", ".github"):
            continue
        cn = f.parent.name
        rest = f.stem[len(cn) + 1:] if f.stem.startswith(cn + "_") else f.stem
        if rest.startswith("beta_"):
            ch, inc = "beta", rest[5:]
        elif rest.startswith("canary_"):
            ch, inc = "canary", rest[7:]
        else:
            ch, inc = "release", rest
        incn = int(inc) if inc.isdigit() else 0
        txt = f.read_text(errors="replace")
        d = devices.setdefault(cn, {"model": None, "soc": None, "first_api_level": None, "channels": {}})
        d["model"] = d["model"] or prop(txt, "ro.product.model", "ro.product.product.model",
                                        "ro.product.system.model", "ro.product.vendor.model")
        soc, socm = prop(txt, "ro.soc.model"), prop(txt, "ro.soc.manufacturer")
        if soc and not d["soc"]:
            d["soc"] = f"{socm} {soc}".strip() if socm else soc
        fa = prop(txt, "ro.product.first_api_level", "ro.board.first_api_level")
        if fa and d["first_api_level"] is None and fa.isdigit():
            d["first_api_level"] = int(fa)
        d["channels"].setdefault(ch, []).append({
            "_incn": incn, "_full": not incomplete(parse(txt)), "prop": f"{cn}/{f.name}",
            "build": prop(txt, "ro.build.id", "ro.build.display.id"),
            "incremental": prop(txt, "ro.build.version.incremental") or inc,
            "security_patch": prop(txt, "ro.build.version.security_patch", "ro.vendor.build.security_patch"),
            "android": prop(txt, "ro.build.version.release"),
            "vbmeta_digest": prop(txt, "ro.boot.vbmeta.digest"),
        })

    out = {"generated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "devices": {}}
    partial = []
    for cn in sorted(devices):
        d = devices[cn]
        chans = {}
        full = {e["incremental"] for es in d["channels"].values() for e in es if e["_full"]}
        for ch in ("release", "beta", "canary"):
            # only complete builds are listed: a partial one misleads, and may sit in the wrong channel
            entries = [e for e in d["channels"].get(ch, []) if e["_full"]]
            partial += [e["prop"] for e in d["channels"].get(ch, [])
                        if not e["_full"] and e["incremental"] not in full]
            if not entries:
                continue
            entries.sort(key=lambda e: e["_incn"], reverse=True)
            builds = [{k: v for k, v in e.items() if k[0] != "_" and v is not None}
                      for e in entries[:KEEP_PER_CHANNEL]]
            top = builds[0]
            entry = {"latest": top["prop"], "build": top.get("build"),
                     "incremental": top.get("incremental"), "security_patch": top.get("security_patch"),
                     "android": top.get("android"), "vbmeta_digest": top.get("vbmeta_digest"),
                     "source": source, "builds": builds,
                     "archive": [e["incremental"] for e in entries[KEEP_PER_CHANNEL:]] or None}
            chans[ch] = {k: v for k, v in entry.items() if v is not None}
        out["devices"][cn] = {"model": d["model"], "soc": d["soc"],
                              "first_api_level": d["first_api_level"], "channels": chans}
        key = vbmeta_key(root / cn)
        if key:
            dev = out["devices"][cn]
            dev["vbmeta_public_key_digest"] = key
            dev["channels"] = dev.pop("channels")   # metadata first, channels last
    for f in partial:
        print(f"not listed, partial and with no complete copy: {f}", file=sys.stderr)
    text = check_contract(out)
    if check:
        cur = json.loads((root / "index.json").read_text())
        strip = lambda x: json.loads(re.sub(r'"source": "[a-z]+"', '"source": ""', json.dumps(x["devices"])))
        nokey = [cn for cn, d in out["devices"].items() if "vbmeta_public_key_digest" not in d]
        if partial:
            raise SystemExit("check failed: partial .prop without a complete copy")
        if nokey:
            raise SystemExit("check failed: no vbmeta_public_key.sha256 for " + ", ".join(nokey))
        if strip(cur) != strip(out):
            raise SystemExit("check failed: index.json does not match the files")
        return out
    tmp = root / "index.json.tmp"
    tmp.write_text(text)
    os.replace(tmp, root / "index.json")   # never leave a half-written manifest behind
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    check = "--check" in args
    args = [a for a in args if a != "--check"]
    source = "seed"
    if "--source" in args:
        i = args.index("--source")
        source = args[i + 1] if i + 1 < len(args) else "seed"
        del args[i:i + 2]
    root = args[0] if args else "."
    res = build_index(root, source=source, check=check)
    print(f"index.json: {len(res['devices'])} devices")

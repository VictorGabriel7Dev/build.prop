#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ======================================================================
#  PIXEL PROP BUILDER  ::  Pixel build.prop archive
#  Extract and distribute the full Pixel build.prop from Google's OTA images.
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
"""Complete build.prop (all partitions) for the three channels, last N of each.

- stable  : official OTA zip (developers.google.com/android/ota) -> payload.bin -> payload_dumper.
- beta/canary : flashstation factory -> image-*.zip -> *.img (or super.img via lpunpack).
For each build it merges the build.prop of ALL partitions (~320 props), ARCHIVES the per-partition ones,
computes `ro.boot.vbmeta.digest` (= verifiedBootHash) and writes `<fork>/<cn>/<cn>[_track]_<inc>.prop`.

Usage: pixel_fullprop.py [--only cheetah,comet] [--tracks stable,beta,canary] [--per-track 4]
                       [--slice i/n] [--fork DIR] [--acervo DIR] [--tmp DIR] [--force]
                       [--lowdisk] [--workers N] [--dry-run]
"""
import sys, os, re, json, struct, hashlib, subprocess, tempfile, shutil, glob, pathlib, importlib.util, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
LIB = HERE / "pixel_factory.py"
_s = importlib.util.spec_from_file_location("pixel_factory", LIB)
pf = importlib.util.module_from_spec(_s); _s.loader.exec_module(pf)

_g = importlib.util.spec_from_file_location("gen_index", HERE / "gen_index.py")
gi = importlib.util.module_from_spec(_g); _g.loader.exec_module(gi)   # what a complete build is, defined once

PROFILES = HERE / "pixel_profiles.json"
# partition bases (super.img expands into these); we accept <base>.img AND <base>_a.img (slot A/B)
PART_BASES = ["system", "system_ext", "product", "vendor", "odm", "system_dlkm", "vendor_dlkm"]
# Every image avbtool reads to compute the vbmeta digest. With one missing there is no digest.
VBMETA_CHAIN = ["vbmeta", "vbmeta_system", "vbmeta_vendor", "boot", "init_boot", "dtbo", "vendor_boot",
                "vendor_kernel_boot", "pvmfw"]
OTA_URL = "https://developers.google.com/android/ota?partial=1"
OTA_COOKIE = "devsite_wall_acks=nexus-ota-tos"
UA = "Mozilla/5.0 (X11; Linux x86_64) pixel_fullprop/1.0"

BOX = """# ======================================================================
#  PIXEL PROP BUILDER  ::  Pixel build.prop archive
#  Extract and distribute the full Pixel build.prop from Google's OTA images.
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
"""


def _arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


def sh(cmd, cwd=None, timeout=1800):
    return subprocess.run(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout)


def download(url, dest, cookie=None, timeout=5400):
    """Downloads url->dest. curl single-stream, RESUMABLE (-C -), with retry.
    aria2 -x16 was abandoned: near the tail dl.google throttles and the parallel segments
    corrupt the zip ('data after end of archive'). 1 connection is slow but intact; parallelism
    comes from downloading DIFFERENT builds at the same time (several --slice)."""
    dest = pathlib.Path(dest)
    cmd = ["curl", "-fSL", "-C", "-", "--retry", "6", "--retry-delay", "3",
           "--retry-all-errors", "-o", str(dest)]
    if cookie:
        cmd += ["-b", cookie]
    cmd.append(url)
    return sh(cmd, timeout=timeout)


def lpunpack_cmd(raw, outdir):
    """lpunpack binary (android-tools) or the unix3dgforce python port (lpunpack.py)."""
    b = shutil.which("lpunpack")
    if b:
        return [b, str(raw), str(outdir)]
    pyl = os.environ.get("LPUNPACK_PY") or str(HERE / "lpunpack.py")
    return ["python3", "-I", pyl, str(raw), str(outdir)]


def payload_dumper():
    """The command on PATH, or the one requirements.sh installs in ./.venv."""
    local = HERE / ".venv" / "bin" / "payload_dumper"
    return shutil.which("payload_dumper") or (str(local) if local.exists() else "payload_dumper")


def bp_paths(img):
    r = subprocess.run(["7z", "l", "-slt", img], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    return [ln[7:] for ln in r.stdout.splitlines()
            if ln.startswith("Path = ") and re.search(r"(^|/)build\.prop$", ln[7:])]


def partition_buildprops(img, scratch):
    """Returns [(relpath, text)] of each build.prop in the partition. 7z first (fast); if 7z cannot
    read the EROFS (new Pixel 11: 'Method=Store/Errors') it falls back to fsck.erofs --extract (universal)."""
    out = []
    img = pathlib.Path(img)
    for p in bp_paths(str(img)):
        d = pathlib.Path(tempfile.mkdtemp(dir=scratch))
        sh(["7z", "x", "-y", str(img), p, f"-o{d}"])
        src = d / p
        if src.exists():
            out.append((p, src.read_text(errors="replace")))
        shutil.rmtree(d, ignore_errors=True)
    if out:
        return out
    # EROFS fallback: extract the FS and grab the build.prop files
    if shutil.which("fsck.erofs"):
        d = pathlib.Path(tempfile.mkdtemp(dir=scratch))
        try:
            sh(["fsck.erofs", f"--extract={d}", "--overwrite", str(img)], timeout=1200)
            for bp in d.rglob("build.prop"):
                rel = str(bp.relative_to(d))
                out.append((rel, bp.read_text(errors="replace")))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    return out


_OTA_CACHE = {}


def ota_builds(code, n):
    """Last N STABLE builds of the codename, from the official OTA page (payload.bin). [{build_id,url}]."""
    if "page" not in _OTA_CACHE:
        req = urllib.request.Request(OTA_URL, headers={"User-Agent": UA, "Cookie": OTA_COOKIE})
        with urllib.request.urlopen(req, timeout=120) as r:
            _OTA_CACHE["page"] = r.read().decode("utf-8", "replace")
    pat = re.compile(r"https://dl\.google\.com/dl/android/aosp/%s-ota-([a-z0-9._]+)-[0-9a-f]+\.zip" % re.escape(code))
    seen, out = set(), []
    for m in pat.finditer(_OTA_CACHE["page"]):
        if m.group(0) not in seen:
            seen.add(m.group(0)); out.append({"build_id": m.group(1), "url": m.group(0)})
    if not out and not re.search(r"/dl/android/aosp/[a-z_]+-ota-[a-z0-9._]+-[0-9a-f]+\.zip", _OTA_CACHE["page"]):
        raise RuntimeError("no OTA build listed for any device")   # an empty or changed page is not "nothing new"
    return out[-n:]


def read_bp_from_imgs(imgdir, acdir, prod_build):
    """Reads the build.prop of each partition in imgdir (accepts super.img via lpunpack), ARCHIVES, MERGES."""
    # super.img (Pixel 11 A16+: dynamic partitions) -> simg2img + lpunpack
    if not any((imgdir / f"{b}{s}.img").exists() for b in PART_BASES for s in ("", "_a")):
        sup = imgdir / "super.img"
        if sup.exists():
            raw = imgdir / "super.raw"
            sh(["simg2img", str(sup), str(raw)])
            if not raw.exists() or raw.stat().st_size == 0:
                raw = sup                              # already unsparsed
            sh(lpunpack_cmd(raw, imgdir), timeout=1800)
            if raw != sup:
                raw.unlink(missing_ok=True)
            sup.unlink(missing_ok=True)
    merged, got = {}, 0
    for base in PART_BASES:
        for ip in sorted(glob.glob(str(imgdir / f"{base}.img")) + glob.glob(str(imgdir / f"{base}_a.img"))):
            ip = pathlib.Path(ip)
            for rel, txt in partition_buildprops(ip, imgdir.parent):
                acdir.mkdir(parents=True, exist_ok=True)
                (acdir / f"{prod_build}--{base}--{rel.replace('/', '--')}").write_text(txt)
                for ln in txt.splitlines():
                    if ln.startswith("ro.") and "=" in ln:
                        k, v = ln.split("=", 1); merged.setdefault(k.strip(), v.strip())
                got += 1
            ip.unlink(missing_ok=True)
    return merged, got


def add_vbmeta(imgdir, merged, acdir, prod_build):
    vb = imgdir / "vbmeta.img"
    avb = HERE / "avbtool"
    if not avb.exists():
        _w = shutil.which("avbtool"); avb = pathlib.Path(_w) if _w else avb
    if vb.exists() and avb.exists():
        try:
            r = subprocess.run(["python3", str(avb), "calculate_vbmeta_digest",
                                "--image", "vbmeta.img", "--hash_algorithm", "sha256"],
                               cwd=str(imgdir), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                               text=True, timeout=120)
            dig = (r.stdout.strip().splitlines() or [""])[-1].strip()
            if re.fullmatch(r"[0-9a-f]{64}", dig):
                merged["ro.boot.vbmeta.digest"] = dig
                acdir.mkdir(parents=True, exist_ok=True)
                (acdir / f"{prod_build}--vbmeta.digest").write_text(dig + "\n")
        except Exception:
            pass


KEY_FILE = "vbmeta_public_key.sha256"


def vbmeta_key_digest(img):
    """SHA-256 of the public key that signs a vbmeta image (AVB header: auxiliary block after the
    authentication one, key offset and size at bytes 64-80)."""
    d = pathlib.Path(img).read_bytes()
    if d[:4] != b"AVB0":
        raise ValueError("not a vbmeta image")
    aux = 256 + struct.unpack(">Q", d[12:20])[0]
    off, size = struct.unpack(">2Q", d[64:80])
    key = d[aux + off:aux + off + size]
    if not size or len(key) != size:
        raise ValueError("vbmeta image without a public key")
    return hashlib.sha256(key).hexdigest()


def record_vbmeta_key(imgdir, devdir, label):
    """Keeps the model's key digest beside its .prop files. The key never changes within a model, so a
    different one is reported as an error and the recorded value stays."""
    try:
        new = vbmeta_key_digest(imgdir / "vbmeta.img")
    except (OSError, ValueError, struct.error) as e:
        print(f"  ! {label}: vbmeta key unreadable ({e})"); return "err"
    f = pathlib.Path(devdir) / KEY_FILE
    if f.exists():
        if f.read_text().strip() != new:
            print(f"  ! {label}: vbmeta key {new} differs from the recorded one"); return "err"
    else:
        f.write_text(new + "\n")
    return "ok"


def missing(props):
    """What a freshly extracted or archived build lacks, "" when nothing: every partition, the incremental
    and the vbmeta digest."""
    lost = gi.incomplete(props)
    for k in ("ro.build.version.incremental", "ro.boot.vbmeta.digest"):
        if not lost and not props.get(k):
            lost = f"no {k}"
    return lost


def archived(path):
    """True when the file is there and complete. Anything less is extracted again."""
    try:
        return not missing(gi.parse(pathlib.Path(path).read_text(errors="replace")))
    except OSError:
        return False


def twin(out):
    """The same build already archived complete under another channel, None when there is none."""
    code, inc = out.parent.name, out.stem.rsplit("_", 1)[1]
    return next((f for f in out.parent.glob(f"{code}*_{inc}.prop") if f != out and archived(f)), None)


def publish(out, merged, got, imgdir, label):
    """The only way a build enters the archive: complete, in one channel, signed by the model's key."""
    lost = missing(merged)
    if lost:
        print(f"  ! {label}: incomplete extraction, {lost} ({len(merged)} props, {got} partitions)"); return "err"
    dup = twin(out)
    if dup:
        print(f"  ! {label}: already archived as {dup.name}"); return "err"
    out.parent.mkdir(parents=True, exist_ok=True)
    if record_vbmeta_key(imgdir, out.parent, label) != "ok":
        return "err"
    write_prop(out, merged)
    print(f"  + {out.parent.name}/{out.name}  ({len(merged)} props, {got} partitions)")
    return "ok"


def write_prop(out, merged):
    body = "".join(f"{k}={v}\n" for k, v in sorted(merged.items()))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(BOX + "\n" + body)


def extract_factory(code, track, b, fork, acervo, tmp, force, dry, lowdisk):
    """beta/canary: flashstation factory (image-*.zip + *.img/super.img)."""
    inc = str(b["build_id"])
    out = pathlib.Path(fork) / code / f"{code}_{track}_{inc}.prop"
    if not force:
        if archived(out):
            return "skip"
        dup = twin(out)
        if dup:   # known before downloading anything
            print(f"  ! {code} {track} {inc}: already archived as {dup.name}"); return "err"
    fac = b["url"].rsplit("/", 1)[1]
    prod_build = re.sub(r"-factory-.*", "", fac)
    if dry:
        print(f"  [dry] {code}/{out.name}  (factory {prod_build})"); return "dry"
    work = pathlib.Path(tempfile.mkdtemp(dir=tmp, prefix=f"{code}_{track}_"))
    try:
        zf = work / fac
        dl = download(b["url"], zf)
        if dl.returncode != 0 or not zf.exists() or zf.stat().st_size < 50_000_000:
            print(f"  ! {code} {track} {inc}: download failed"); return "err"
        sh(["7z", "x", "-y", str(zf)], cwd=str(work)); zf.unlink()
        inner = next(iter(glob.glob(str(work / "**/image-*.zip"), recursive=True)), None)
        if not inner:
            print(f"  ! {code} {track} {inc}: image-*.zip missing"); return "err"
        inner = pathlib.Path(inner); imgdir = inner.parent
        acdir = pathlib.Path(acervo) / prod_build
        if not lowdisk:
            sh(["7z", "x", "-y", str(inner)], cwd=str(imgdir))
        else:
            for img in PART_BASES + ["super"] + VBMETA_CHAIN:
                sh(["7z", "x", "-y", str(inner), f"{img}.img", f"-o{imgdir}"])
        merged, got = read_bp_from_imgs(imgdir, acdir, prod_build)
        add_vbmeta(imgdir, merged, acdir, prod_build)
        return publish(out, merged, got, imgdir, f"{code} {track} {inc}")
    except subprocess.TimeoutExpired:
        print(f"  ! {code} {track} {inc}: TIMEOUT"); return "err"
    finally:
        shutil.rmtree(work, ignore_errors=True)


def extract_url(code, track, build, url, fork, acervo, tmp, force, dry):
    """Extracts from an explicit FACTORY URL (source: tracker). track='' => stable (no token).
    Names by the REAL ro.build.version.incremental (post-extraction), like extract_ota."""
    devdir = pathlib.Path(fork) / code
    tok = f"_{track}" if track and track != "stable" else ""
    bid_up = build.upper()
    if not force:
        for f in glob.glob(str(devdir / f"{code}{tok}_*.prop")):
            if f"ro.build.id={bid_up}\n" in pathlib.Path(f).read_text(errors="replace") and archived(f):
                return "skip"   # we already have this build FULL
    fac = url.rsplit("/", 1)[1]
    prod_build = re.sub(r"-factory-.*", "", fac)
    if dry:
        print(f"  [dry] {code}{tok} {build}"); return "dry"
    work = pathlib.Path(tempfile.mkdtemp(dir=tmp, prefix=f"{code}_{track or 'stable'}_"))
    try:
        zf = work / fac
        dl = download(url, zf)
        if dl.returncode != 0 or not zf.exists() or zf.stat().st_size < 50_000_000:
            print(f"  ! {code} {track} {build}: download failed"); return "err"
        sh(["7z", "x", "-y", str(zf)], cwd=str(work)); zf.unlink()
        inner = next(iter(glob.glob(str(work / "**/image-*.zip"), recursive=True)), None)
        if not inner:
            print(f"  ! {code} {track} {build}: image-*.zip missing"); return "err"
        inner = pathlib.Path(inner); imgdir = inner.parent
        acdir = pathlib.Path(acervo) / prod_build
        sh(["7z", "x", "-y", str(inner)], cwd=str(imgdir))
        merged, got = read_bp_from_imgs(imgdir, acdir, prod_build)
        add_vbmeta(imgdir, merged, acdir, prod_build)
        real_inc = merged.get("ro.build.version.incremental", build)
        out = devdir / f"{code}{tok}_{real_inc}.prop"
        return publish(out, merged, got, imgdir, f"{code} {track or 'stable'} {build}")
    except subprocess.TimeoutExpired:
        print(f"  ! {code} {track} {build}: TIMEOUT"); return "err"
    finally:
        shutil.rmtree(work, ignore_errors=True)


def extract_ota(code, b, fork, acervo, tmp, force, dry, workers):
    """stable: official OTA zip -> payload.bin -> payload_dumper -> *.img."""
    bid = b["build_id"]
    bid_up = bid.upper()
    devdir = pathlib.Path(fork) / code
    # do we already have this stable? (ro.build.id matches) -> skip without downloading
    if not force:
        for f in glob.glob(str(devdir / f"{code}_[0-9]*.prop")):
            if f"ro.build.id={bid_up}\n" in pathlib.Path(f).read_text(errors="replace") and archived(f):
                return "skip"
    prod_build = f"{code}-{bid}"
    if dry:
        print(f"  [dry] {code} stable {bid}"); return "dry"
    work = pathlib.Path(tempfile.mkdtemp(dir=tmp, prefix=f"{code}_stable_"))
    try:
        zf = work / b["url"].rsplit("/", 1)[1]
        dl = download(b["url"], zf, cookie=OTA_COOKIE)
        if dl.returncode != 0 or not zf.exists() or zf.stat().st_size < 50_000_000:
            print(f"  ! {code} stable {bid}: download failed"); return "err"
        sh(["7z", "e", "-y", str(zf), "payload.bin", f"-o{work}"]); zf.unlink()
        payload = work / "payload.bin"
        if not payload.exists():
            print(f"  ! {code} stable {bid}: payload.bin missing"); return "err"
        imgdir = work / "out"; imgdir.mkdir()
        # FS + vbmeta chain: avbtool calculate_vbmeta_digest needs vbmeta + vbmeta_system/vendor
        # + boot/init_boot/dtbo/vendor_boot/... (otherwise it breaks on a missing 'boot.img'). With them the
        # stable OTA gets a native ro.boot.vbmeta.digest (no backfill).
        parts = ",".join(PART_BASES + VBMETA_CHAIN)
        r = sh([payload_dumper(), "--partitions", parts, "--workers", str(workers),
                "--out", str(imgdir), str(payload)], timeout=2400)
        if r.returncode != 0 and not any(imgdir.glob("*.img")):
            print(f"  ! {code} stable {bid}: payload_dumper failed (exit {r.returncode})"); return "err"
        payload.unlink(missing_ok=True)
        acdir = pathlib.Path(acervo) / prod_build
        merged, got = read_bp_from_imgs(imgdir, acdir, prod_build)
        add_vbmeta(imgdir, merged, acdir, prod_build)
        real_inc = merged.get("ro.build.version.incremental", bid)
        out = devdir / f"{code}_{real_inc}.prop"
        # the pre-check already skipped what is archived complete: this is a new build, or an old partial
        # copy of the same incremental that becomes complete
        return publish(out, merged, got, imgdir, f"{code} stable {bid}")
    except subprocess.TimeoutExpired:
        print(f"  ! {code} stable {bid}: TIMEOUT"); return "err"
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    tracks = [t for t in ("stable", "beta", "canary") if t in set(_arg("--tracks", "stable,beta,canary").split(","))]
    only = set(_arg("--only").split(",")) if "--only" in sys.argv else None
    per_track = int(_arg("--per-track", "4"))
    fork = _arg("--fork", ".")
    acervo = _arg("--acervo", str(pathlib.Path(tempfile.gettempdir()) / "buildprop-acervo"))
    tmp = _arg("--tmp", str(pathlib.Path(tempfile.gettempdir()) / "buildprop-work"))
    workers = int(_arg("--workers", "4"))
    force = "--force" in sys.argv
    lowdisk = "--lowdisk" in sys.argv
    dry = "--dry-run" in sys.argv
    os.makedirs(tmp, exist_ok=True)
    if "--from-list" in sys.argv:
        items = json.loads(pathlib.Path(_arg("--from-list")).read_text())
        if "--slice" in sys.argv:
            i, n = (int(x) for x in _arg("--slice").split("/")); items = items[i::n]
        tally = {}
        for cn, track, build, url in items:
            r = extract_url(cn, track, build, url, fork, acervo, tmp, force, dry)
            tally[r] = tally.get(r, 0) + 1; sys.stdout.flush()
        return done(tally)
    if PROFILES.exists():
        codenames = list(json.loads(PROFILES.read_text())["pixels"].keys())
        if only:
            codenames = [c for c in codenames if c in only]
    elif only:
        codenames = list(only)   # no profile index here: the device list is the caller's --only
    else:
        print("need --only <device[,device...]> (no pixel_profiles.json present)"); return 2
    if "--slice" in sys.argv:
        i, n = (int(x) for x in _arg("--slice").split("/")); codenames = codenames[i::n]
    tally = {}
    for code in codenames:
        served, empty = 0, []
        # stable: OTA page
        if "stable" in tracks:
            try:
                builds = ota_builds(code, per_track)
                served += len(builds); empty += [] if builds else ["stable"]
                for b in builds:
                    r = extract_ota(code, b, fork, acervo, tmp, force, dry, workers)
                    tally[r] = tally.get(r, 0) + 1; sys.stdout.flush()
            except Exception as e:
                served += 1   # already counted as an error, not as an unknown device
                print(f"{code}: ota ERROR {type(e).__name__}: {str(e)[:60]}")
                tally["err"] = tally.get("err", 0) + 1
        # beta/canary: flashstation
        if "beta" in tracks or "canary" in tracks:
            try:
                builds = pf.list_builds(f"{code}_beta")
            except Exception as e:
                print(f"{code}: list ERROR {type(e).__name__}: {str(e)[:50]}")
                tally["err"] = tally.get("err", 0) + 1; continue
            served += len(builds); empty += [] if builds else ["beta/canary"]
            by = {"beta": [], "canary": []}
            for b in builds:
                t = "canary" if b.get("canary") else "beta"
                if t in tracks and len(by[t]) < per_track:
                    by[t].append(b)
            for t in ("beta", "canary"):
                if t in tracks:
                    for b in by[t]:
                        r = extract_factory(code, t, b, fork, acervo, tmp, force, dry, lowdisk)
                        tally[r] = tally.get(r, 0) + 1; sys.stdout.flush()
        if empty and served:   # the source is up and only stopped serving this device
            print(f"::warning::{code}: Google lists no {' or '.join(empty)} build for this device")
        elif empty:
            print(f"{code}: ERROR no build in any source, check the codename")
            tally["err"] = tally.get("err", 0) + 1
    return done(tally)


def done(tally):
    """Prints the tally. Non-zero when anything failed, so a broken run is never read as a quiet one."""
    print(f"\nDONE ok:{tally.get('ok',0)} skip:{tally.get('skip',0)} err:{tally.get('err',0)} dry:{tally.get('dry',0)}")
    return 1 if tally.get("err") else 0


if __name__ == "__main__":
    sys.exit(main())

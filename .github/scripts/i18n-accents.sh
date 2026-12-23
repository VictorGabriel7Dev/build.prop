#!/bin/sh
# ======================================================================
#  PIXEL PROP BUILDER  ::  browsable, auto-updated archive of real Pixel build.prop data
#  Straight from Google's official factory and OTA images - full, all partitions, with vbmeta.digest.
#
#  Copyright (C) 2026  VictorGabriel7Dev
#  SPDX-License-Identifier: GPL-3.0-or-later
#
#  Free software under the GNU GPL v3 or later. Copyleft: distribute a modified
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
set -u

# --- floors (tuned against the real fleet; see tooling/AUDIT.md) ---
CONTENT_FLOOR=400   # min non-whitespace chars to judge a file at all
KEYS_FLOOR=15       # ...or this many json keys (a lang json with many short values is still substantial)
ABS_ACCENT_FLOOR=3  # a substantial file with fewer non-ASCII bytes than this is a clean fold
RATIO_PERMILLE=2    # ...or density below 2 per-mille (0.2%); the leanest real file (it) is >2x this

# accented-Latin langs that reliably carry diacritics -> CHECKED
CHECKED=" es fr it pt de cs pl sv tr vi ro hu hr sk "
# recognized as translations but NOT accent-checked (near-ASCII Latin + non-Latin scripts)
EXCLUDED=" en nl id ar fa hi ja ko th zh ru uk be bg el he kk mk sr sl et lv lt fi da nb no "

in_checked()  { case "$CHECKED" in *" $1 "*) return 0 ;; *) return 1 ;; esac; }
is_known()    { case "$CHECKED$EXCLUDED" in *" $1 "*) return 0 ;; *) return 1 ;; esac; }

# lang_code_of <path> -> prints the translation language code, or nothing if the file is not a recognized
# translation (filters update.json / module.prop / README.md / ARCHITECTURE.md ... which carry no code).
lang_code_of() {
	f=$1; base=${f##*/}
	case "$base" in
	*.json)
		# <code>.json whose stem is a known language code (update.json, package.json, ... are skipped)
		stem=${base%.json}
		is_known "$stem" && printf '%s' "$stem"
		;;
	*.md)
		# 1) under a <code>/ directory: .../<code>/USER-GUIDE.md
		parent=${f%/*}; pdir=${parent##*/}
		if is_known "$pdir"; then printf '%s' "$pdir"; return; fi
		stem=${base%.md}
		# 2) README.<code>.md / name.<code>.md  (last dot-segment is the code)
		case "$stem" in
		*.*) seg=${stem##*.}; if is_known "$seg"; then printf '%s' "$seg"; return; fi ;;
		esac
		# 3) <code>-something.md  (prefix before the first dash)
		case "$stem" in
		*-*) pre=${stem%%-*}; if is_known "$pre"; then printf '%s' "$pre"; return; fi ;;
		esac
		;;
	esac
}

if [ "${1:-}" = "--self-test" ]; then
	# A substantial pt translation that lost its diacritics (accent-stripped "clean fold") must FAIL;
	# the same file WITH its accents must pass. Travels with the vendored copy into module CI.
	st=$(mktemp -d); mkdir -p "$st/ok" "$st/bad"
	i=1; { echo '{'; while [ "$i" -le 20 ]; do printf '  "k%d": "configuração não removível, você está na pré-ação número %d",\n' "$i" "$i"; i=$((i+1)); done; echo '  "z": "fim"'; echo '}'; } > "$st/ok/pt.json"
	i=1; { echo '{'; while [ "$i" -le 20 ]; do printf '  "k%d": "configuracao nao removivel, voce esta na pre-acao numero %d",\n' "$i" "$i"; i=$((i+1)); done; echo '  "z": "fim"'; echo '}'; } > "$st/bad/pt.json"
	"$0" "$st/ok"  >/dev/null 2>&1 && _ok=0 || _ok=$?
	"$0" "$st/bad" >/dev/null 2>&1 && _bad=0 || _bad=$?
	rm -rf "$st"
	if [ "${_ok:-9}" = 0 ] && [ "${_bad:-9}" = 1 ]; then
		echo "SELF-TEST OK: accented pt passes, accent-stripped pt FAILs"; exit 0
	fi
	echo "SELF-TEST FAIL: accented=$_ok (want 0), stripped=$_bad (want 1)"; exit 1
fi

[ "$#" -gt 0 ] || { echo "usage: i18n-accents.sh <dir> [<dir>...]" >&2; exit 2; }
for d; do [ -d "$d" ] || { echo "i18n-accents: not a directory: $d" >&2; exit 2; }; done

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT INT TERM

flagged=0
checked=0

# Collect candidate translation files from the actual filesystem, pruning vcs/build/dep dirs.
find "$@" \( -name .git -o -name build -o -name .gradle -o -name .cxx -o -name node_modules \) -prune \
	-o -type f \( -name '*.json' -o -name '*.md' \) -print 2>/dev/null | sort > "$tmp"

while IFS= read -r f; do
	[ -n "$f" ] || continue
	code=$(lang_code_of "$f")
	[ -n "$code" ] || continue        # not a recognized translation file
	in_checked "$code" || continue     # recognized but not accent-bearing (en/nl/id/non-Latin) -> skip

	# metrics: non-whitespace content size, json key count, non-ASCII byte count
	content=$(( $(LC_ALL=C tr -d '[:space:]' < "$f" | wc -c) ))
	nonascii=$(( $(LC_ALL=C tr -d '\000-\177' < "$f" | wc -c) ))
	keys=0
	case "$f" in *.json) keys=$(( $(grep -oE '"[^"]+"[[:space:]]*:' "$f" 2>/dev/null | wc -l) )) ;; esac

	# substantial? (otherwise a tiny file, can't judge, skip clean)
	if [ "$content" -le "$CONTENT_FLOOR" ] && [ "$keys" -le "$KEYS_FLOOR" ]; then
		continue
	fi
	checked=$((checked + 1))
	[ "$content" -gt 0 ] || continue

	permille=$(( nonascii * 1000 / content ))
	if [ "$nonascii" -lt "$ABS_ACCENT_FLOOR" ] || [ "$permille" -lt "$RATIO_PERMILLE" ]; then
		printf '::error::i18n-accents: ASCII-folded translation: %s (lang=%s, non-ASCII=%s, content=%s, density=%s per-mille), accented-Latin diacritics appear stripped\n' \
			"$f" "$code" "$nonascii" "$content" "$permille" >&2
		flagged=$((flagged + 1))
	fi
done < "$tmp"

if [ "$flagged" -gt 0 ]; then
	printf 'i18n-accents: FAIL, %d accented-Latin translation(s) look ASCII-folded (diacritics lost); re-sync from the un-folded source\n' "$flagged" >&2
	exit 1
fi
printf 'i18n-accents: OK, %d accented-Latin translation(s) checked, all retain diacritics\n' "$checked"
exit 0

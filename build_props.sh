#!/bin/bash
# ======================================================================
#  PIXEL PROP BUILDER  ::  Pixel build.prop archive
#  Extract and distribute the full Pixel build.prop from Google's OTA images.
#
#  Copyright (C) 2026  @T3SL4 & VictorGabriel7Dev
#  SPDX-License-Identifier: GPL-3.0-or-later
#  Fork of Pixel-Props/build.prop by @T3SL4.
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

# Using util_functions.sh
[ -f "util_functions.sh" ] && . ./util_functions.sh || { echo "util_functions.sh not found" && exit 1; }

# Start processing directories (default to ./extracted_images)
process_directories "${BASH_SOURCE[0]}" "$1"

# Merge every ro.* property of every partition. The first partition that defines a key wins, in the same
# order pixel_fullprop.py uses.
files=()
for part in system system_ext product vendor odm system_dlkm vendor_dlkm; do
  [ -d "$dir/extracted/$part" ] || continue
  while IFS= read -r -d '' f; do files+=("$f"); done < <(find "$dir/extracted/$part" -type f -name build.prop -print0 | sort -z)
done
[ ${#files[@]} -gt 0 ] || print_message "No build.prop found in \"$dir\"" error

awk '/^ro\./ && (i = index($0, "=")) { k = substr($0, 1, i - 1); if (!(k in seen)) { seen[k]; print } }' "${files[@]}" |
  LC_ALL=C sort -t= -k1,1 >"$dir/system.prop"

print_message "Built $(grep -c '' "$dir/system.prop") properties from ${#files[@]} build.prop files" info
print_message "Props saved to \"$dir\"" debug

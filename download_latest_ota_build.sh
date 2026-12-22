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

# At least one argument has to be provided
[ -z "$1" ] && print_message "Please provide at least one argument (OTA device codename) !" error

print_message "Downloading OTA builds for the following devices: $(
  IFS=,
  echo "${*:1}"
)…" info
unset IFS

# Make sure download directory exists
mkdir -p "dl"

# Build a list of URL to be downloaded
BUILD_URL_LIST=()

# This script downloads the latest OTA build for a list of devices.
# The device names are passed as arguments to the script.
for device_name in "$@"; do # Loop over each argument (device name)

  # Extract any possible Android version from the device name
  android_version=$(echo "$device_name" | grep -oP '\K\d+')

  # Check if the Android version is between 14 and 17, otherwise print warning
  [[ $android_version -ge 14 && $android_version -le 17 ]] || print_message "Android version isn't between 14 and 17, Trying anyway…" warning

  # Assign android_version, defaulting to 15 if not set
  android_version="${android_version:-15}"

  # Remove any numbers from the device name
  device_name=${device_name//[^[:alpha:]_]/}

  # Check if the device name contains "_beta"
  if [[ $device_name == *_beta* ]]; then
    # If it does, fetch the URL of the latest beta build for the device from the beta builds page
    # The grep command extracts the URL of the zip file for the device
    # The tail command gets the last URL in the list (the latest build)
    last_build_url=$(curl -b "devsite_wall_acks=nexus-ota-tos" -Ls "https://developer.android.com/about/versions/$android_version/download-ota?partial=1" | grep -oP "https://\S+${device_name}\S+\.zip" | tail -1)
  else
    # If the device name does not contain "_beta", fetch the URL of the latest non-beta build for the device from the non-beta builds page
    # The grep command extracts the URL of the zip file for the device
    # The sed command removes unicode strings
    # The awk command filters out lines with more than one comma (ignoring custom locked builds)
    # The tail command gets the last URL in the list (the latest build)
    last_build_url=$(curl -b "devsite_wall_acks=nexus-ota-tos" -Ls 'https://developers.google.com/android/ota?partial=1' | grep -oP "\d+(\.\d+)+ \([^)]+\).*?https://\S+${device_name}\S+zip" | sed -n 's/\\u003c\/td\\u003e\\n    \\u003ctd\\u003e\\u003ca href=\\"/ /p' | awk -F',' 'NF<=2' | tail -1 | grep -Eo "(https\S+)")
  fi

  if [[ -n $last_build_url ]]; then
    # Print a message indicating that the download is starting
    print_message "Downloading OTA build for ${device_name^} (\"$last_build_url\")…" debug

    # Add the URL to the list.
    BUILD_URL_LIST+=("$last_build_url")

    # Download the build using wget
    # wget --tries=inf --show-progress -P ./dl -q "$last_build_url" &
  fi
done

# Check if the URL list has at least one item
[ ${#BUILD_URL_LIST[@]} -lt 1 ] && print_message "No download were found for the specified model or version." error

# Download the build using aria2. Single connection/segment (-x1 -s1 -j1): parallel segments
# corrupt the zip tail ("data after end of archive"), the pattern abandoned in pixel_fullprop.py.
aria2c -Z -m0 -x1 -s1 -j1 --file-allocation=none --enable-rpc=false --optimize-concurrent-downloads=true --disable-ipv6=true --allow-overwrite=true --remove-control-file=true --always-resume=true --download-result=full --summary-interval=0 -d ./dl "${BUILD_URL_LIST[@]}"
print_message "Download complete" info

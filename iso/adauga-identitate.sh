#!/usr/bin/env bash
# Adaugă culorile și sigla CarpatOS în instalator: adauga-identitate.sh intrare.iso iesire.iso
# Anaconda suprapune singură images/product.img peste sistemul instalatorului.
set -euo pipefail
in=$(realpath "$1") out=$(realpath -m "$2") aici=$(cd "$(dirname "$0")" && pwd)
[ -s "$in" ] || { echo "Lipsește $in" >&2; exit 1; }
img=$(mktemp --suffix=.img); trap 'rm -f "$img"' EXIT
(cd "$aici/product" && find . | sort | cpio -o -H newc --owner=0:0 --quiet) | gzip -9 >"$img"
chmod 644 "$img"; rm -f "$out"
xorriso -indev "$in" -outdev "$out" -boot_image any replay -map "$img" /images/product.img -commit
implantisomd5 --force "$out"

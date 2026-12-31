#!/usr/bin/env bash
# Face carpatos-actualizare-1.1.sh din radacina/: construieste.sh iesire.sh
set -euo pipefail
cd "$(dirname "$0")"
t=$(mktemp); trap 'rm -f -- "${t:?}"' EXIT
chmod -R u=rwX,go=rX radacina
tar --sort=name --owner=0 --group=0 --mtime=@0 -cJf "$t" -C radacina usrlocal etc
{ sed "s/@SUMA@/$(sha256sum "$t" | cut -d' ' -f1)/" antet.sh; cat "$t"; } >"$1"
chmod 755 "$1"

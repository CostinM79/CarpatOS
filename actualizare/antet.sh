#!/usr/bin/env bash
# Actualizarea CarpatOS 1.1. Rulează: bash carpatos-actualizare-1.1.sh
set -euo pipefail
VERSIUNE=1.1
SUMA=@SUMA@
stop() { printf '\n%s\n' "$*" >&2; exit 1; }

[ "$(id -u)" != 0 ] || stop "Rulează fără sudo: bash $0"
grep -q '^NAME="\?CarpatOS' /etc/os-release 2>/dev/null || stop "Actualizarea este doar pentru CarpatOS."
[ -x /usr/libexec/carpatos/fundal-live ] || stop "Ai o versiune mai veche de CarpatOS. Instaleaz-o întâi pe cea din 30 decembrie 2026."
command -v sudo >/dev/null || stop "Lipsește comanda sudo."

T=$(mktemp -d)
trap 'rm -rf -- "${T:?}"' EXIT
linie=$(awk '/^__DATE__$/ {print NR + 1; exit}' "$0")
tail -n +"$linie" "$0" >"$T/date.tar.xz"
[ "$(sha256sum "$T/date.tar.xz" | cut -d' ' -f1)" = "$SUMA" ] || stop "Fișierul este incomplet. Descarcă-l din nou."
mkdir "$T/r"
tar -xJf "$T/date.tar.xz" -C "$T/r"

echo "CarpatOS $VERSIUNE: teme pe regiuni, fundal după ora zilei, bare noi, „Astăzi în România”, sunete și ghid."
oras=
if [ -t 0 ]; then
  read -rp "Orașul tău pentru vreme, de exemplu Cluj-Napoca (Enter ca să alegi mai târziu): " oras
fi

C=${XDG_CONFIG_HOME:-${HOME:?}/.config}
k=$C/carpatos/inainte-$VERSIUNE
if [ ! -d "$k" ]; then
  mkdir -p "$k"
  for f in kdeglobals plasmarc kwinrc plasmashellrc plasma_workspace.notifyrc plasma-org.kde.plasma.desktop-appletsrc; do
    [ ! -f "$C/$f" ] || cp -p "$C/$f" "$k/$f"
  done
fi

echo "Acum îți cere parola contului, ca să copieze fișierele în sistem."
sudo bash -euo pipefail -s "$T/r" <<'ROOT'
r=$1
mkdir -p /usr/local/{bin,libexec,share}
(cd "$r/usrlocal" && tar -cf - --owner=0 --group=0 .) | tar -xf - -C /usr/local/ --no-overwrite-dir -m
(cd "$r/etc" && tar -cf - --owner=0 --group=0 .) | tar -xf - -C /etc/ --no-overwrite-dir -m
{ (cd "$r/usrlocal" && find . -type f -printf '/usr/local/%P\n'); (cd "$r/etc" && find . -type f -printf '/etc/%P\n'); } | sort >/usr/local/share/carpatos/fisiere.txt
if command -v restorecon >/dev/null && selinuxenabled 2>/dev/null; then
  restorecon -RF /usr/local/{bin/carpatos,libexec/carpatos,share/carpatos,share/doc/carpatos} /etc/systemd/system/carpatos-imn.service /etc/systemd/user/carpatos-fundal-live.service.d /etc/xdg/autostart/carpatos-sunet-conectare.desktop
fi
systemctl daemon-reload 2>/dev/null || true
systemctl enable carpatos-imn.service >/dev/null 2>&1 || true
ROOT

P=/usr/local/bin/carpatos
[ -z "$oras" ] || "$P" oras "$oras" || true
# Animații ușoare: fereastra minimizată curge în bară, ca pe macOS
kwriteconfig6 --file kwinrc --group Plugins --key magiclampEnabled true
kwriteconfig6 --file kwinrc --group Plugins --key squashEnabled false
# Sunetul KDE de la conectare s-ar suprapune peste cel al regiunii
kwriteconfig6 --file plasma_workspace.notifyrc --group Event/startkde --key Action ""
qdbus-qt6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
systemctl --user daemon-reload 2>/dev/null || true
if systemctl --user is-active --quiet plasma-plasmashell.service 2>/dev/null; then
  echo "Reîncarc desktopul; barele dispar câteva secunde."
  systemctl --user restart plasma-plasmashell.service
  "$P" aspect || echo "Barele nu au putut fi aranjate acum. Rulează mai târziu: carpatos aspect"
fi
"$P" regiune "$("$P" regiune)" || true
echo
echo "GATA. Regiunea se schimbă din cercul colorat din bara de sus. Comanda „carpatos” arată tot ce e nou."
echo "Imnul se aude de la următoarea pornire. Pentru revenire: carpatos actualizare inapoi"
exit 0
__DATE__

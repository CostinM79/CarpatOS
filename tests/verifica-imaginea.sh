#!/usr/bin/env bash
# Rulează verificările în interiorul imaginii: tests/verifica-imaginea.sh <imagine>
set -u
MOTOR=${MOTOR:-$(command -v podman || command -v docker)}
"$MOTOR" run --rm -i "${1:?folosire: $0 <imagine>}" bash -s <<'T'
picate=0
t() { local n=$1; shift; if "$@" >/tmp/out 2>&1; then echo "ok    $n"; else echo "PICAT $n"; sed 's/^/      /' /tmp/out | head -5; picate=$((picate+1)); fi; }
KS=/usr/share/kde-settings/kde-profile/default/xdg
t "nume sistem"              grep -q '^NAME="CarpatOS"' /usr/lib/os-release
t "locale ro_RO"             bash -c 'LC_ALL=ro_RO.UTF-8 locale -k LC_TIME | grep -qi "ianuarie"'
t "limba implicita"          grep -q 'LANG=ro_RO.UTF-8' /etc/locale.conf
t "corector ortografic"      test -e /usr/share/hunspell/ro_RO.dic
t "driver RTL8821CE"         modinfo -k "$(ls /usr/lib/modules)" rtw88_8821ce
t "driver RTL8822CE"         modinfo -k "$(ls /usr/lib/modules)" rtw88_8822ce
t "optiune disable_aspm"     bash -c 'modinfo -k "$(ls /usr/lib/modules)" -p rtw88_pci  | grep -q "^disable_aspm:"'
t "optiune disable_lps_deep" bash -c 'modinfo -k "$(ls /usr/lib/modules)" -p rtw88_core | grep -q "^disable_lps_deep:"'
t "firmware Wi-Fi"           bash -c 'ls /usr/lib/firmware/rtw88/rtw8821c_fw.bin* /usr/lib/firmware/rtw88/rtw8822c_fw.bin*'
t "SELinux enforcing"        grep -q '^SELINUX=enforcing' /etc/selinux/config
t "firewall public"          grep -q '^DefaultZone=public' /etc/firewalld/firewalld.conf
t "shim si kernel semnate"   rpm -q shim-x64 grub2-efi-x64 kernel-core
t "actualizari = stage"      grep -q '^AutomaticUpdatePolicy=stage' /etc/rpm-ostreed.conf
t "temporizator sistem"      systemctl is-enabled rpm-ostreed-automatic.timer
t "fara repornire automata"  bash -c '[ "$(systemctl is-enabled bootc-fetch-apply-updates.timer)" != enabled ]'
t "serviciu aplicatii"       systemctl is-enabled carpatos-aplicatii.service
t "temporizator aplicatii"   systemctl is-enabled carpatos-actualizare-aplicatii.timer
t "unitati systemd valide"   systemd-analyze verify /usr/lib/systemd/system/carpatos-*.service /usr/lib/systemd/system/carpatos-*.timer
t "marcaj aplicatii"         grep -q '^ConditionPathExists=!/var/lib/carpatos/aplicatii-gata' /usr/lib/systemd/system/carpatos-aplicatii.service
t "depozit Flathub"          grep -q '^GPGKey=' /etc/flatpak/remotes.d/flathub.flatpakrepo
t "tema implicita"           grep -q 'LookAndFeelPackage=org.carpatos.light' $KS/kdeglobals
t "4 spatii de lucru"        grep -q '^Number=4' $KS/kwinrc
for v in light dark; do
  t "tema $v"                python3 -m json.tool /usr/share/plasma/look-and-feel/org.carpatos.$v/metadata.json
done
t "fundal"                   test -s /usr/share/wallpapers/CarpatOS/contents/images/1920x1080.jpg
t "scurtaturi web"           desktop-file-validate /usr/share/applications/carpatos-m365.desktop /usr/share/applications/carpatos-teams.desktop /usr/share/applications/carpatos-cautare.desktop
# Prima pornire fara internet: esueaza, nu pune marcajul, reincearca apoi reuseste.
mkdir -p /tmp/f; cat >/tmp/f/flatpak <<'F'
#!/bin/bash
[ -e /tmp/online ] || exit 1
echo "$*" >>/tmp/apeluri
F
chmod +x /tmp/f/flatpak; mkdir -p /var/lib
I="env PATH=/tmp/f:$PATH /usr/libexec/carpatos/instaleaza-aplicatii"
t "offline: esueaza"         bash -c "! $I"
t "offline: fara marcaj"     test ! -e /var/lib/carpatos/aplicatii-gata
touch /tmp/online
t "online: reuseste"         $I
t "online: marcaj"           test -e /var/lib/carpatos/aplicatii-gata
t "online: toate aplicatiile" bash -c '[ "$(grep -c install /tmp/apeluri)" = "$(grep -vc "^\(#\|$\)" /usr/share/carpatos/aplicatii.list)" ]'
# Comanda carpatos
t "carpatos verifica"          carpatos verifica
t "wifi-stabil da"           bash -c 'carpatos wifi-stabil da && grep -q disable_aspm=1 /etc/modprobe.d/carpatos-wifi.conf'
t "wifi-stabil nu"           bash -c 'carpatos wifi-stabil nu && [ ! -e /etc/modprobe.d/carpatos-wifi.conf ]'
t "comanda gresita"          bash -c '! carpatos abc'
echo; [ $picate = 0 ] && echo "Toate verificarile au trecut." || { echo "$picate verificari picate."; exit 1; }
T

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
t "fundaluri noi"           test -s /usr/share/wallpapers/CarpatOS-Voievozi/contents/images/1920x1080.jpg -a -s /usr/share/wallpapers/CarpatOS-Cultura/contents/images/1920x1080.jpg
t "fundal la conectare si blocare" bash -c '[ "$(grep -h ^Image= '$KS'/kscreenlockerrc /usr/lib/plasmalogin/defaults.conf | sort -u)" = "Image=file:///usr/share/wallpapers/CarpatOS/" ]'
t "pictograme implicite"    bash -c 'sed -n "/^.Icons/,/^$/p" '$KS'/kdeglobals | grep -q "^Theme=CarpatOS$"'
t "pictograme fara legaturi rupte" bash -c '[ -z "$(find -L /usr/share/icons/CarpatOS /usr/share/icons/CarpatOS-dark -type l)" ]'
t "pictograme SVG valide"   python3 -c "import glob,xml.dom.minidom as m;f=glob.glob('/usr/share/icons/CarpatOS/*/*/*.svg');[m.parse(x) for x in f];assert len(f)>500"
t "tema de pornire"         grep -q '^Theme=carpatos' /etc/plymouth/plymouthd.conf
L=$(lsinitrd /usr/lib/modules/*/initramfs.img 2>/dev/null); I() { grep -q "$1" <<<"$L"; }
t "initramfs: tema"         I 'themes/carpatos/watermark.png'
t "initramfs: ostree"       I 'ostree-prepare-root'
t "initramfs: criptare"     I 'systemd-cryptsetup'
t "initramfs: disc NVMe"    I 'nvme.ko'
t "initramfs: grafica Intel" I 'i915.ko'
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
t "ArtCraft: 20 aplicatii"   bash -c '[ "$(grep -c " artcraft-oci$" /tmp/apeluri /usr/share/carpatos/aplicatii.list | tail -1 | cut -d: -f2)" = 20 ] && [ "$(grep -c "or-update artcraft-oci ai" /tmp/apeluri)" = 20 ]'
t "ArtCraft: cheia oficiala" bash -c 'mkdir -m700 -p /tmp/g; sed -n "s/^GPGKey=//p" /etc/flatpak/remotes.d/artcraft-oci.flatpakrepo | base64 -d | gpg --homedir /tmp/g --show-keys --with-colons | grep -q "^fpr.*2B76741B414AAD6CD33E631213A005C0B9D7C3ED"'
t "sesiune D-Bus in servicii" bash -c 'command -v dbus-run-session && [ $(grep -l "ExecStart=/usr/bin/dbus-run-session" /usr/lib/systemd/system/carpatos-*.service | wc -l) = 2 ]'
# Font
t "font implicit"            bash -c '[ "$(grep -c "=MedievalSharp," '$KS'/kdeglobals)" = 5 ] && fc-match MedievalSharp | grep -q "MedievalSharp.ttf"'
t "font: diacritice"         bash -c 'for c in 103 e2 ee 219 21b 102 c2 ce 218 21a; do fc-list ":family=MedievalSharp:charset=$c" | grep -q . || exit 1; done'
t "font: licenta"            grep -q "SIL Open Font License" /usr/share/fonts/carpatos/OFL.txt
# Fundal live, cu o Plasma falsa si fara internet real
t "fundal live pornit"       bash -c 'systemctl --global is-enabled carpatos-fundal-live.timer && XDG_RUNTIME_DIR=/tmp systemd-analyze --user verify /usr/lib/systemd/user/carpatos-fundal-live.timer'
useradd -m proba 2>/dev/null; printf '#!/bin/bash\necho "$1" >>/tmp/fundaluri\n' >/tmp/f/plasma-apply-wallpaperimage; chmod +x /tmp/f/plasma-apply-wallpaperimage
P() { runuser -u proba -- env HOME=/var/home/proba PATH=/tmp/f:$PATH "$@"; }
mkdir -p /var/home/proba; chown proba /var/home/proba
t "live: alt fundal respectat" bash -c "$(declare -f P); mkdir -p /var/home/proba/.config; echo Image=/home/x/poza.jpg >/var/home/proba/.config/plasma-org.kde.plasma.desktop-appletsrc; chown -R proba /var/home/proba; P /usr/libexec/carpatos/fundal-live && [ ! -e /tmp/fundaluri ]"
rm -f /var/home/proba/.config/plasma*
t "live: offline pastreaza"  bash -c "$(declare -f P); ! P env https_proxy=http://127.0.0.1:9 /usr/libexec/carpatos/fundal-live && [ ! -e /tmp/fundaluri ]"
t "live: nu"                 bash -c "$(declare -f P); P carpatos fundal-live nu && grep -q CarpatOS/ /tmp/fundaluri && P /usr/libexec/carpatos/fundal-live && [ \$(wc -l </tmp/fundaluri) = 1 ]"
t "font clasic si inapoi"    bash -c "$(declare -f P); P carpatos font clasic && grep -q '^font=Noto Sans,10' /var/home/proba/.config/kdeglobals && P carpatos font arhaic && grep -q '^font=MedievalSharp,11' /var/home/proba/.config/kdeglobals"
t "font din fisier"          bash -c "$(declare -f P); P carpatos font /usr/share/fonts/google-carlito-fonts/Carlito-Regular.ttf && grep -q '^font=Carlito,11' /var/home/proba/.config/kdeglobals"
# Noutatile 1.1
rm -rf /var/home/proba/.config
t "1.1: versiune"            grep -qx 1.1 /usr/share/carpatos/versiune
t "1.1: fara cai /usr/local" bash -c '! grep -rlI "/usr/local/" /usr/libexec/carpatos /usr/bin/carpatos /usr/share/carpatos /usr/share/plasma/plasmoids/org.carpatos.* /usr/lib/systemd/system/carpatos-* /usr/lib/systemd/user/carpatos-* /etc/xdg/autostart/carpatos-* /usr/share/applications/carpatos-*'
t "1.1: imn activat"         systemctl is-enabled carpatos-imn.service
t "1.1: unitate imn"         systemd-analyze verify /usr/lib/systemd/system/carpatos-imn.service
t "1.1: tema implicita"      bash -c 'grep -q "^ColorScheme=CarpatOS-romania-Luminos" '$KS'/kdeglobals && for v in light dark; do d=/usr/share/plasma/look-and-feel/org.carpatos.$v/contents; grep -q "name=carpatos-romania" $d/defaults && [ -f /usr/share/color-schemes/$(sed -n "s/^ColorScheme=//p" $d/defaults).colors ] && [ $(grep -c "org.carpatos" $d/layouts/*.js) = 2 ] || exit 1; done'
t "1.1: pictograme recolorabile" bash -c '[ $(grep -l "^FollowsColorScheme=true" /usr/share/icons/CarpatOS*/index.theme | wc -l) = 2 ]'
t "1.1: ghid"                bash -c 'grep -q "ISO-ul 1.1" /usr/share/doc/carpatos/ghid-instalare-carpatos.html && desktop-file-validate /usr/share/applications/carpatos-ghid.desktop'
for c in plasma-apply-colorscheme plasma-apply-desktoptheme pw-play; do printf '#!/bin/bash\necho "%s $*" >>/tmp/apel11\n' $c >/tmp/f/$c; done; chmod +x /tmp/f/*; : >/tmp/apel11; : >/tmp/fundaluri; chmod 666 /tmp/apel11 /tmp/fundaluri
for r in romania maramures bucovina ardeal oltenia dobrogea banat; do
  t "1.1: regiune $r"        bash -c "$(declare -f P); P carpatos regiune $r && grep -q 'desktoptheme carpatos-$r' /tmp/apel11 && grep -q '/usr/share/carpatos/sunete/$r.wav' /tmp/apel11 && grep -q '/usr/share/carpatos/fundaluri/$r/' /tmp/fundaluri && [ -f /usr/share/plasma/desktoptheme/carpatos-$r/colors ]"
done
t "1.1: oras"                bash -c "$(declare -f P); P carpatos oras Sibiu && ! P carpatos oras Gotham"
t "1.1: comanda veche"       bash -c "$(declare -f P); P carpatos >/tmp/aj 2>&1; grep -q wifi-stabil /tmp/aj && grep -q 'carpatos regiune' /tmp/aj && ! grep -q inapoi /tmp/aj /usr/bin/carpatos && bash -n /usr/bin/carpatos && [ -s /usr/share/carpatos/aspect.js ]"
rm -f /tmp/fundaluri; rm -rf /var/home/proba/.config
# Comanda carpatos
t "carpatos verifica"          carpatos verifica
t "wifi-stabil da"           bash -c 'carpatos wifi-stabil da && grep -q disable_aspm=1 /etc/modprobe.d/carpatos-wifi.conf'
t "wifi-stabil nu"           bash -c 'carpatos wifi-stabil nu && [ ! -e /etc/modprobe.d/carpatos-wifi.conf ]'
t "comanda gresita"          bash -c '! carpatos abc'
echo; [ $picate = 0 ] && echo "Toate verificarile au trecut." || { echo "$picate verificari picate."; exit 1; }
T

#!/usr/bin/env bash
# Rulat în container: instalare, verificări, control cu fișier stricat, revenire.
set -u; ok=0; bad=0
t() { local n=$1; shift; if "$@" >/tmp/o 2>&1; then ok=$((ok+1)); else bad=$((bad+1)); echo "PICAT $n"; tail -4 /tmp/o; fi; }
mkdir -p /var/usrlocal /var/home; useradd -m proba; echo 'proba ALL=(ALL) NOPASSWD: ALL' >/etc/sudoers.d/p
P() { runuser -u proba -- env HOME=/var/home/proba PATH=/tmp/f:/usr/local/bin:/usr/bin "$@"; }
mkdir -p /tmp/f; for c in plasma-apply-wallpaperimage plasma-apply-colorscheme plasma-apply-desktoptheme pw-play qdbus-qt6; do printf '#!/bin/bash\necho "%s $*" >>/tmp/apeluri\n' $c >/tmp/f/$c; done; chmod +x /tmp/f/*; : >/tmp/apeluri; chmod 666 /tmp/apeluri
runuser -u proba -- mkdir -p /var/home/proba/.config; echo '[General]' | tee /var/home/proba/.config/kdeglobals >/dev/null; chown proba /var/home/proba/.config/kdeglobals
find /etc /usr/local/ -xdev -type f | sort >/tmp/inainte
head -c 3000000 /r/a.sh >/tmp/stricat.sh
t "fisier trunchiat refuzat" bash -c "$(declare -f P); ! P bash /tmp/stricat.sh </dev/null && [ ! -e /usr/local/bin/carpatos ]"
t "refuza root" bash -c '! bash /r/a.sh'
t "instalare" P bash /r/a.sh </dev/null
t "instalare repetata" P bash /r/a.sh </dev/null
t "/usr neatins" bash -c '[ -L /usr/local ]'
t "imn activat" systemctl is-enabled carpatos-imn.service
t "unitati valide" bash -c 'systemd-analyze verify /etc/systemd/system/carpatos-imn.service'
t "timer nou" bash -c 'XDG_RUNTIME_DIR=/tmp systemctl --user cat carpatos-fundal-live.service 2>/dev/null | grep -q /usr/local/libexec/carpatos/fundal || grep -q fundal /etc/systemd/user/carpatos-fundal-live.service.d/*.conf'
t "SELinux: serviciul porneste prin python3" bash -c 'matchpathcon "$(readlink -f /usr/bin/python3)" | grep -q bin_t && grep -q "^ExecStart=/usr/bin/python3" /etc/systemd/system/carpatos-imn.service'
for r in romania maramures bucovina ardeal oltenia dobrogea banat; do t "regiune $r" bash -c "$(declare -f P); : >/tmp/apeluri; P carpatos regiune $r && grep -q 'desktoptheme carpatos-$r' /tmp/apeluri && grep -q 'fundaluri/$r/' /tmp/apeluri && grep -q 'sunete/$r.wav' /tmp/apeluri && [ -f /usr/local/share/color-schemes/CarpatOS-$r-Luminos.colors ] && [ \$(ls /usr/local/share/carpatos/fundaluri/$r | wc -l) = 8 ]"; done
t "regiune necunoscuta" bash -c "$(declare -f P); ! P carpatos regiune ../x"
t "sunete nu" bash -c "$(declare -f P); P carpatos sunete nu; : >/tmp/apeluri; P carpatos regiune banat; ! grep -q pw-play /tmp/apeluri"
t "oras" bash -c "$(declare -f P); P carpatos oras Iași && ! P carpatos oras Gotham && [ \"\$(cat /var/home/proba/.config/carpatos/oras)\" = Iași ]"
t "comanda veche merge" bash -c "$(declare -f P); P carpatos wifi-stabil 2>&1 | grep -qi carpatos || P carpatos altceva | grep -q wifi-stabil"
t "fundal zi" bash -c "$(declare -f P); : >/tmp/apeluri; P carpatos fundal zi && grep -q fundaluri/banat /tmp/apeluri"
t "respecta alt fundal" bash -c "$(declare -f P); echo Image=/home/x/a.jpg >/var/home/proba/.config/plasma-org.kde.plasma.desktop-appletsrc; : >/tmp/apeluri; P /usr/local/libexec/carpatos/fundal; ! grep -q wallpaper /tmp/apeluri"
t "placa de sunet" python3 -B - <<'Q'
import importlib.machinery, importlib.util as u
l = importlib.machinery.SourceFileLoader("imn", "/usr/local/libexec/carpatos/imn"); m = u.module_from_spec(u.spec_from_loader("imn", l)); l.exec_module(m)
a = "card 0: PCH [HDA Intel PCH], device 3: HDMI 0 [HDMI 0]\ncard 0: PCH [HDA Intel PCH], device 0: ALC236 Analog [ALC236 Analog]\n"
b = "card 1: sofhdadsp [sof-hda-dsp], device 3: HDMI1 (*) []\ncard 1: sofhdadsp [sof-hda-dsp], device 0: HDA Analog (*) []\n"
assert m.placa(a) == ("0", "0") and m.placa(b) == ("1", "0") and m.placa("") is None
Q
t "imn fara placa iese curat" /usr/local/libexec/carpatos/imn
t "revenire" P carpatos actualizare inapoi
find /etc /usr/local/ -xdev -type f | sort >/tmp/dupa
t "nimic ramas" bash -c 'diff <(grep -v "^/etc/\(ld.so\|sudoers\)" /tmp/inainte) <(grep -v "^/etc/\(ld.so\|sudoers\)" /tmp/dupa)'
t "setarile puse la loc" bash -c 'cmp <(echo "[General]") /var/home/proba/.config/kdeglobals && ls -d /var/home/proba/.config/carpatos/setari-1.1-*/inainte-1.1'
echo "$ok trecute, $bad picate"

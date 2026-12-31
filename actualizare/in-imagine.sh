#!/usr/bin/env bash
# Pune actualizarea direct în imagine: in-imagine.sh radacina/ (apelat din build.sh)
# Pe laptop fișierele stau în /usr/local; în imagine locul lor este /usr.
set -euxo pipefail
s=$(mktemp -d); cp -a --no-preserve=ownership "$1/." "$s/"; cd "$s"
rm -f usrlocal/share/carpatos/dezinstaleaza
# Comanda din 1.0 devine baza celei noi
mv /usr/bin/carpatos /usr/libexec/carpatos/carpatos-baza
sed -i 's#/usr/bin/carpatos#/usr/libexec/carpatos/carpatos-baza#g; /^inapoi() {/,/^}/d; /actualizare inapoi/d' usrlocal/bin/carpatos
grep -rlIZ '/usr/local/' . | xargs -0 sed -i 's#/usr/local/#/usr/#g'
sed -i '/^RequiresMountsFor=/d' etc/systemd/system/carpatos-imn.service
cp -r usrlocal/. /usr/
install -Dm644 etc/systemd/system/carpatos-imn.service /usr/lib/systemd/system/carpatos-imn.service
install -Dm644 -t /usr/lib/systemd/user/carpatos-fundal-live.service.d etc/systemd/user/carpatos-fundal-live.service.d/*.conf
install -Dm644 -t /etc/xdg/autostart etc/xdg/autostart/*.desktop
systemctl enable carpatos-imn.service

KS=/usr/share/kde-settings/kde-profile/default/xdg
sed -i 's/^ColorScheme=.*/ColorScheme=CarpatOS-romania-Luminos/' $KS/kdeglobals
printf '\n[Plugins]\nmagiclampEnabled=true\nsquashEnabled=false\n' >>$KS/kwinrc
printf '[Event/startkde]\nAction=\n' >$KS/plasma_workspace.notifyrc
cd /; rm -rf -- "${s:?}"

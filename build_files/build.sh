#!/usr/bin/env bash
set -euxo pipefail
cp -a --no-preserve=ownership /ctx/system_files/. /

# dbus-daemon: depozitul ArtCraft (OCI) cere o sesiune D-Bus și în serviciile de sistem
# Limba română și fonturi cu aceleași dimensiuni ca Calibri, Cambria, Arial, Times New Roman
dnf -y install glibc-langpack-ro hunspell-ro firefox-langpacks \
  google-carlito-fonts google-crosextra-caladea-fonts liberation-fonts-all dbus-daemon

# Identitate proprie; ID rămâne „fedora” pentru uneltele care fac ISO-ul
sed -i -e 's/^NAME=.*/NAME="CarpatOS"/' \
  -e 's/^PRETTY_NAME=.*/PRETTY_NAME="CarpatOS (Fedora Remix)"/' \
  -e 's/^DEFAULT_HOSTNAME=.*/DEFAULT_HOSTNAME="carpatos"/' \
  -e 's/^LOGO=.*/LOGO=carpatos/' -e '/^BUG_REPORT_URL=/d' -e '/^SUPPORT_URL=/d' /usr/lib/os-release

# Aspect implicit
KS=/usr/share/kde-settings/kde-profile/default/xdg
sed -i -e 's/^LookAndFeelPackage=.*/LookAndFeelPackage=org.carpatos.light\nDefaultLightLookAndFeel=org.carpatos.light\nDefaultDarkLookAndFeel=org.carpatos.dark/' \
  -e 's/^ColorScheme=.*/ColorScheme=CarpatOSLight/' $KS/kdeglobals
# Aceeași imagine la conectare și la blocarea ecranului
sed -i 's#/usr/share/wallpapers/Fedora/#/usr/share/wallpapers/CarpatOS/#' $KS/kscreenlockerrc /usr/lib/plasmalogin/defaults.conf
printf '\n[Desktops]\nNumber=4\nRows=1\n' >>$KS/kwinrc
# Doar secțiunea [Icons]; altfel s-ar schimba și alte chei Theme=
sed -i '/^\[Icons\]/,/^\[/ s/^Theme=.*/Theme=CarpatOS/' $KS/kdeglobals
# Fontul interfeței; cel cu lățime fixă rămâne neschimbat. „carpatos font” îl schimbă.
for c in font menuFont toolBarFont; do sed -i "s/^$c=.*/$c=MedievalSharp,11,-1,5,50,0,0,0,0,0/" $KS/kdeglobals; done
sed -i 's/^smallestReadableFont=.*/smallestReadableFont=MedievalSharp,9,-1,5,50,0,0,0,0,0/' $KS/kdeglobals
grep -q '^\[WM\]' $KS/kdeglobals && sed -i '/^\[WM\]/a activeFont=MedievalSharp,11,-1,5,50,0,0,0,0,0' $KS/kdeglobals ||
  printf '\n[WM]\nactiveFont=MedievalSharp,11,-1,5,50,0,0,0,0,0\n' >>$KS/kdeglobals
fc-cache -s
# Regiuni, fundal după ora zilei, bare, „Astăzi în România”, sunete, ghid
bash /ctx/actualizare/in-imagine.sh /ctx/actualizare/radacina
systemctl --global enable carpatos-fundal-live.timer
gtk-update-icon-cache -q /usr/share/icons/hicolor || true

# Aplicații: Flathub în locul depozitului Flatpak al Fedora
mkdir -p /etc/flatpak/remotes.d
curl -fsSL https://dl.flathub.org/repo/flathub.flatpakrepo -o /etc/flatpak/remotes.d/flathub.flatpakrepo
systemctl mask flatpak-add-fedora-repos.service
systemctl enable carpatos-aplicatii.service carpatos-actualizare-aplicatii.timer

# Actualizările se descarcă singure și se aplică la următoarea repornire
sed -i 's/^#\?AutomaticUpdatePolicy=.*/AutomaticUpdatePolicy=stage/' /etc/rpm-ostreed.conf
grep -q '^AutomaticUpdatePolicy=stage' /etc/rpm-ostreed.conf || echo 'AutomaticUpdatePolicy=stage' >>/etc/rpm-ostreed.conf
systemctl enable rpm-ostreed-automatic.timer

# Zona „FedoraWorkstation” lasă deschise porturile 1025-65535
sed -i 's/^DefaultZone=.*/DefaultZone=public/' /etc/firewalld/firewalld.conf

# Ecranul de pornire se află în initramfs, deci acesta trebuie refăcut (aceleași opțiuni ca Fedora)
printf '[Daemon]\nTheme=carpatos\n' >/etc/plymouth/plymouthd.conf
KVER=$(ls /usr/lib/modules)
mkdir -p /var/tmp /var/roothome
DRACUT_NO_XATTR=1 dracut --force --reproducible --no-hostonly --add ostree --kver "$KVER" "/usr/lib/modules/$KVER/initramfs.img"
chmod 0600 "/usr/lib/modules/$KVER/initramfs.img"

dnf clean all
rm -rf /var/cache/* /var/log/* /var/lib/dnf /run/dnf /var/tmp/* /var/roothome

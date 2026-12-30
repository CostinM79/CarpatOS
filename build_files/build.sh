#!/usr/bin/env bash
set -euxo pipefail
cp -a --no-preserve=ownership /ctx/system_files/. /

# Limba română și fonturi cu aceleași dimensiuni ca Calibri, Cambria, Arial, Times New Roman
dnf -y install glibc-langpack-ro hunspell-ro firefox-langpacks \
  google-carlito-fonts google-crosextra-caladea-fonts liberation-fonts-all

# Identitate proprie; ID rămâne „fedora” pentru uneltele care fac ISO-ul
sed -i -e 's/^NAME=.*/NAME="Poiana OS"/' \
  -e 's/^PRETTY_NAME=.*/PRETTY_NAME="Poiana OS (Fedora Remix)"/' \
  -e 's/^DEFAULT_HOSTNAME=.*/DEFAULT_HOSTNAME="poiana"/' \
  -e 's/^LOGO=.*/LOGO=poiana/' -e '/^BUG_REPORT_URL=/d' -e '/^SUPPORT_URL=/d' /usr/lib/os-release

# Aspect implicit
KS=/usr/share/kde-settings/kde-profile/default/xdg
sed -i -e 's/^LookAndFeelPackage=.*/LookAndFeelPackage=org.poiana.light\nDefaultLightLookAndFeel=org.poiana.light\nDefaultDarkLookAndFeel=org.poiana.dark/' \
  -e 's/^ColorScheme=.*/ColorScheme=PoianaLight/' $KS/kdeglobals
printf '\n[Desktops]\nNumber=4\nRows=1\n' >>$KS/kwinrc
gtk-update-icon-cache -q /usr/share/icons/hicolor || true

# Aplicații: Flathub în locul depozitului Flatpak al Fedora
mkdir -p /etc/flatpak/remotes.d
curl -fsSL https://dl.flathub.org/repo/flathub.flatpakrepo -o /etc/flatpak/remotes.d/flathub.flatpakrepo
systemctl mask flatpak-add-fedora-repos.service
systemctl enable poiana-aplicatii.service poiana-actualizare-aplicatii.timer

# Actualizările se descarcă singure și se aplică la următoarea repornire
sed -i 's/^#\?AutomaticUpdatePolicy=.*/AutomaticUpdatePolicy=stage/' /etc/rpm-ostreed.conf
grep -q '^AutomaticUpdatePolicy=stage' /etc/rpm-ostreed.conf || echo 'AutomaticUpdatePolicy=stage' >>/etc/rpm-ostreed.conf
systemctl enable rpm-ostreed-automatic.timer

# Zona „FedoraWorkstation” lasă deschise porturile 1025-65535
sed -i 's/^DefaultZone=.*/DefaultZone=public/' /etc/firewalld/firewalld.conf

dnf clean all
rm -rf /var/cache/* /var/log/* /var/lib/dnf /run/dnf

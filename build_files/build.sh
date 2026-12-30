#!/usr/bin/env bash
set -euxo pipefail
cp -a --no-preserve=ownership /ctx/system_files/. /

# Limba română și fonturi cu aceleași dimensiuni ca Calibri, Cambria, Arial, Times New Roman
dnf -y install glibc-langpack-ro hunspell-ro firefox-langpacks \
  google-carlito-fonts google-crosextra-caladea-fonts liberation-fonts-all

# Identitate proprie; ID rămâne „fedora” pentru uneltele care fac ISO-ul
sed -i -e 's/^NAME=.*/NAME="CarpatOS"/' \
  -e 's/^PRETTY_NAME=.*/PRETTY_NAME="CarpatOS (Fedora Remix)"/' \
  -e 's/^DEFAULT_HOSTNAME=.*/DEFAULT_HOSTNAME="carpatos"/' \
  -e 's/^LOGO=.*/LOGO=carpatos/' -e '/^BUG_REPORT_URL=/d' -e '/^SUPPORT_URL=/d' /usr/lib/os-release

# Aspect implicit
KS=/usr/share/kde-settings/kde-profile/default/xdg
sed -i -e 's/^LookAndFeelPackage=.*/LookAndFeelPackage=org.carpatos.light\nDefaultLightLookAndFeel=org.carpatos.light\nDefaultDarkLookAndFeel=org.carpatos.dark/' \
  -e 's/^ColorScheme=.*/ColorScheme=CarpatOSLight/' $KS/kdeglobals
printf '\n[Desktops]\nNumber=4\nRows=1\n' >>$KS/kwinrc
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

dnf clean all
rm -rf /var/cache/* /var/log/* /var/lib/dnf /run/dnf

# Poiana OS

Sistem de operare pentru lucru la birou, gândit pentru HP 250 G8. Pornește de la Fedora Kinoite 45 cu KDE Plasma.

## Ce conține

| Inspirație | Ce găsești |
|---|---|
| Windows | meniu Start (`Meta`), alipirea ferestrelor (`Meta`+săgeți), istoric clipboard (`Meta`+`V`), monitor de sistem (`Meta`+`Esc`) |
| macOS | bară sus cu meniul aplicației, dock, căutare (`Alt`+`Spațiu`), vedere de ansamblu (`Meta`+`W`) |
| Linux | 4 spații de lucru, aplicații Flatpak izolate, SELinux, revenire la versiunea anterioară |

`Meta` este tasta cu sigla Windows. Tema închisă: Configurări de sistem → Teme globale → „Poiana întunecată”.

**Programe:** Firefox este inclus. LibreOffice, OnlyOffice, Thunderbird, Okular (PDF), Gwenview, calculatorul și Zoom
se instalează singure la prima conectare la internet; durează, în funcție de conexiune. Microsoft 365 și Teams se deschid în browser.

**Actualizări:** sistemul le descarcă singur și le aplică la următoarea repornire. Nu repornește niciodată fără tine.

## 1. Obține fișierul ISO

Ai nevoie de un calculator și de un cont GitHub gratuit.

1. Creează un depozit GitHub **public**, de exemplu `poiana-os`, cu ramura `main`.
2. Încarcă tot conținutul acestui dosar, inclusiv dosarul ascuns `.github`.
3. Deschide **Actions → Construiește Poiana OS → Run workflow** și lasă bifată opțiunea ISO.
4. La final, descarcă `poiana-os-iso` din pagina rulării. Fișierul se păstrează 5 zile.
5. În profilul tău, la **Packages → poiana-os → Package settings**, verifică să fie **Public**.
   Altfel laptopul nu poate descărca actualizările.

## 2. Verifică laptopul înainte să ștergi ceva

ISO-ul Poiana conține doar instalatorul, deci nu poți încerca sistemul de pe stick. Pentru probă:

1. Pune pe un stick ediția oficială **Fedora KDE Plasma Desktop**, care pornește fără instalare.
2. Pe HP: la pornire apasă `Esc`, apoi `F9`, și alege stickul.
3. Deconectează-te și autentifică-te de câteva ori; fundalul și bara trebuie să apară de fiecare dată.
   Încearcă apoi Wi-Fi, Bluetooth, sunetul, camera și trecerea în sleep, urmată de revenire.

Dacă Wi-Fi-ul merge acolo, folosești aceleași drivere și aici.

## 3. Instalează

**Instalarea pe tot discul șterge Windows și toate fișierele.** Fă întâi o copie a documentelor pe un disc extern.
Dacă discul are BitLocker, salvează și cheia de recuperare.

1. Scrie ISO-ul pe un stick de cel puțin 16 GB, cu Fedora Media Writer sau cu Rufus în modul „DD”. Stickul se șterge.
2. Pornește de pe stick, cu `Esc`, apoi `F9`. Secure Boot poate rămâne activ.
3. Alege limba română, tastatura și discul. **Bifează criptarea discului** și notează parola: fără ea, datele nu se mai pot recupera.
4. Creează utilizatorul tău, ca administrator.

## Întreținere

```
poiana verifica            # Wi-Fi, Bluetooth, Secure Boot, SELinux, criptare
poiana wifi-stabil da      # dacă Wi-Fi-ul se întrerupe (consumă puțin mai multă baterie)
poiana wifi-stabil nu      # revine la setarea inițială
```

**Ceva s-a stricat după o actualizare?** Alege versiunea anterioară din meniul de pornire, apoi rulează `sudo bootc rollback`.

**Un program doar pentru Windows:** instalează „Bottles” din Discover și încearcă-l acolo. Dacă nu merge, folosește
„Boxes” pentru un Windows virtual, cu licență separată. Pentru varianta aceasta sunt de preferat 16 GB RAM.

## Limite cunoscute

- **Ecran negru în emulator.** Într-un emulator lent, fără placă grafică, la unele porniri au lipsit fundalul și barele,
  deși ferestrele mergeau. Fedora Kinoite nemodificat a făcut la fel, deci nu vine din Poiana, dar cauza exactă nu e stabilită.
  Dacă apare pe laptop: `Ctrl`+`Alt`+`T`, apoi `systemctl --user restart plasma-plasmashell`. În emulator nu a ajutat mereu.
- Fluxul GitHub și instalarea de pe ISO nu au fost încă rulate cap-coadă.
- Meniul aplicației din bara de sus apare la programele KDE. Firefox și altele își păstrează meniul în fereastră.
- Pe unitățile Wi-Fi Realtek, Bluetooth-ul poate avea probleme după sleep. Netestat pe un HP 250 G8 real.
- Imaginea publicată nu are semnătură criptografică proprie. Protecția ei este contul tău GitHub, așa că activează autentificarea în doi pași.
- Proiect personal, un Fedora Remix, fără legătură cu Fedora, Microsoft, Apple sau HP.

## Modificări

- Aplicații: `system_files/usr/share/poiana/aplicatii.list`
- Culori: `system_files/usr/share/color-schemes/`
- Bare și dock: `system_files/usr/share/plasma/look-and-feel/`
- Pachete și setări de sistem: `build_files/build.sh`
- Verificări: `tests/verifica-imaginea.sh <imagine>`

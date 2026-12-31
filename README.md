# CarpatOS

Sistem de operare pentru lucru la birou, gândit pentru HP 250 G8. Pornește de la Fedora Kinoite 45 cu KDE Plasma.

## Ce conține

| Inspirație | Ce găsești |
|---|---|
| Windows | meniu Start (`Meta`), alipirea ferestrelor (`Meta`+săgeți), istoric clipboard (`Meta`+`V`), monitor de sistem (`Meta`+`Esc`) |
| macOS | bară sus cu meniul aplicației, dock, căutare (`Alt`+`Spațiu`), vedere de ansamblu (`Meta`+`W`) |
| Linux | 4 spații de lucru, aplicații Flatpak izolate, SELinux, revenire la versiunea anterioară |

`Meta` este tasta cu sigla Windows. Tema închisă: Configurări de sistem → Teme globale → „CarpatOS întunecat”.

**Programe:** Firefox este inclus. LibreOffice, OnlyOffice, Thunderbird, Okular (PDF), Gwenview, calculatorul și Zoom
se instalează singure la prima conectare la internet. Microsoft 365 și Teams se deschid în browser.

**Suita ArtCraft:** toate cele 20 de aplicații din depozitul oficial (PhotoCraft, VectorCraft, PdfCraft, WordCraft, GridCraft,
DeckCraft, DesignCraft, FigCraft, LightCraft, FilmCraft, EffectCraft, AniCraft, SoundCraft, StencilCraft, TextureCraft,
MaterialCraft, CADCraft, Craft Anything, ArtCraft Studio și ArtCraft Launcher) se instalează după programele de birou:
circa 2,4 GB de descărcat, 5,3 GB pe disc, plus componentele comune. Sunt în dezvoltare timpurie, deci lucrează pe copii ale fișierelor.
Pe cele de care nu ai nevoie le dezinstalezi din Discover și nu mai revin.

**Fundal live:** România văzută din satelitul Meteosat, cu o imagine nouă la fiecare 10 minute (circa 0,2-0,4 MB fiecare; ©EUMETSAT).
Fără internet rămâne ultima imagine sau peisajul desenat. Dacă alegi alt fundal din Setări, cel live se oprește singur.
Tot acolo găsești „CarpatOS: peisaje și monumente”, „CarpatOS: voievozi” și „CarpatOS: oameni de cultură”.

**Font:** MedievalSharp (licență liberă OFL), cu ă, â, î, ș, ț. Fontul „Arhaic Românesc” nu poate fi inclus, fiindcă nu are
o licență clară de redistribuire; dacă ai fișierul, îl pui cu `carpatos font cale/fișier.ttf`.

**Noutățile din 1.1:** șapte teme de regiune (cercul colorat din dreapta sus), desene de fundal după ora zilei și anotimp care
alternează cu imaginea din satelit, bare plutitoare, widgetul „Astăzi în România”, scurte fragmente muzicale și imnul la pornire.
În Meniul Start găsești și ghidul de instalare. Sursele înregistrărilor sunt în `/usr/share/doc/carpatos/sunete.txt`.

**Actualizări:** sistemul le descarcă singur și le aplică la următoarea repornire. Nu repornește niciodată fără tine.

## 1. Obține fișierul ISO

Ai nevoie de un calculator și de un cont GitHub gratuit.

1. Creează un depozit GitHub **public**, de exemplu `carpatos`, cu ramura `main`.
2. Încarcă tot conținutul acestui dosar, inclusiv dosarul ascuns `.github`.
3. Deschide **Actions → Construiește CarpatOS → Run workflow** și lasă bifată opțiunea ISO.
4. La final, descarcă `carpatos-iso` din pagina rulării. Fișierul se păstrează 5 zile.
5. În profilul tău, la **Packages → carpatos → Package settings**, verifică să fie **Public**.
   Altfel laptopul nu poate descărca actualizările.

## 2. Verifică laptopul înainte să ștergi ceva

ISO-ul CarpatOS conține doar instalatorul, deci nu poți încerca sistemul de pe stick. Pentru probă:

1. Pune pe un stick ediția oficială **Fedora KDE Plasma Desktop**, care pornește fără instalare.
2. Pe HP: la pornire apasă `Esc`, apoi `F9`, și alege stickul.
3. Încearcă apoi Wi-Fi, Bluetooth, sunetul, camera și trecerea în sleep, urmată de revenire.

Dacă Wi-Fi-ul merge acolo, folosești aceleași drivere și aici.

## 3. Instalează

**Instalarea pe tot discul șterge Windows și toate fișierele.** Fă întâi o copie a documentelor pe un disc extern.
Dacă discul are BitLocker, salvează și cheia de recuperare.

1. Scrie ISO-ul pe un stick de cel puțin 16 GB, cu Fedora Media Writer sau cu Rufus în modul „DD”. Stickul se șterge.
2. Pornește de pe stick, cu `Esc`, apoi `F9`. Secure Boot poate rămâne activ.
3. Alege limba română, tastatura și discul. **Bifează criptarea discului** și notează parola: fără ea, datele nu se mai pot recupera.
4. Pe ISO-uri mai vechi decât 1.1 nu apăsa „Nu instala încărcătorul (bootloader)”; în 1.1 opțiunea a fost scoasă.
5. Creează utilizatorul tău și bifează că este administrator. Instalatorul pornește direct în română.

## Întreținere

```
carpatos verifica            # Wi-Fi, Bluetooth, Secure Boot, SELinux, criptare
carpatos wifi-stabil da      # dacă Wi-Fi-ul se întrerupe (consumă puțin mai multă baterie)
carpatos wifi-stabil nu      # revine la setarea inițială
carpatos fundal-live da|nu   # pornește sau oprește fundalul din satelit
carpatos fundal-live https://…   # imaginea unei camere web (adresa directă a unei imagini)
carpatos regiune ardeal      # romania, maramures, bucovina, ardeal, oltenia, dobrogea, banat
carpatos fundal zi|live|alternativ   # desenul zilei, satelitul sau pe rând
carpatos oras "Sibiu"        # orașul pentru vreme
carpatos sunete da|nu        # fragmentele muzicale
carpatos imn da|nu           # imnul la pornire
carpatos font arhaic|clasic  # fontul arhaic sau unul obișnuit, mai ușor de citit
carpatos font fișier.ttf     # orice alt font
```

**Ceva s-a stricat după o actualizare?** Alege versiunea anterioară din meniul de pornire, apoi rulează `sudo bootc rollback`.

**Un program doar pentru Windows:** instalează „Bottles” din Discover și încearcă-l acolo. Dacă nu merge, folosește
„Boxes” pentru un Windows virtual, cu licență separată. Pentru varianta aceasta sunt de preferat 16 GB RAM.

## Limite cunoscute

- ISO-ul construit local, fără GitHub, **nu primește actualizări de sistem**. Le activezi după ce publici imaginea:
  `sudo bootc switch ghcr.io/costinm79/carpatos:latest`, apoi repornești. Aplicațiile Flatpak se actualizează oricum.
- GitHub oprește construirea săptămânală după 60 de zile fără modificări în depozit. O repornești din **Actions → Construiește CarpatOS → Enable workflow**.
- Meniul aplicației din bara de sus apare la programele KDE. Firefox și altele își păstrează meniul în fereastră.
- Pe unitățile Wi-Fi Realtek, Bluetooth-ul poate avea probleme după sleep. Netestat pe un HP 250 G8 real.
- Imaginea publicată nu are semnătură criptografică proprie. Protecția ei este contul tău GitHub, așa că activează autentificarea în doi pași.
- Proiect personal, un Fedora Remix, fără legătură cu Fedora, Microsoft, Apple sau HP.

## Modificări

- Aplicații: `system_files/usr/share/carpatos/aplicatii.list`
- Pictograme, fundaluri, ecran de pornire: `arta/`; instalator: `iso/product/`
- Culori: `system_files/usr/share/color-schemes/`
- Bare și dock: `system_files/usr/share/plasma/look-and-feel/`
- Pachete și setări de sistem: `build_files/build.sh`
- Verificări: `tests/verifica-imaginea.sh <imagine>`

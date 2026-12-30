# Design: distribuție Linux pentru HP 250 G8

Stare: aprobat în conversație la 2026-12-30.

## Intenție
Sistem de operare pentru lucru zilnic la birou pe un HP 250 G8, cu interfață vie care
îmbină idei din Windows, macOS și Linux. (Scopul „sistem principal” este presupunerea noastră,
comunicată utilizatorului și necontestată.)

## Obiective
- Imagine construită automat, instalabilă de pe stick USB.
- Limba română, temă deschisă și închisă.
- Din Windows: meniu Start, alipirea ferestrelor, istoric clipboard, monitor de sistem.
- Din macOS: bară sus cu meniul aplicației, dock, căutare rapidă, vedere de ansamblu.
- Din Linux: spații de lucru, aplicații izolate (Flatpak), disc criptat, revenire la versiunea anterioară.
- Programe: LibreOffice, OnlyOffice, Thunderbird, browser, PDF, Teams, Zoom, Microsoft 365 în browser.

## Ce nu facem
- Kernel sau sistem scris de la zero; copii ale programelor, siglelor sau temelor Microsoft/Apple.
- Windows virtual preinstalat (alegerea noastră: opțional, fiindcă nu s-a cerut un program anume).

## Constrângeri
- Wi-Fi Realtek RTL8821CE sau RTL8822CE: se testează înainte de instalare.
- 8 GB RAM la multe unități, 4 GB la unele: fără servicii grele pornite implicit.
- Secure Boot și SELinux rămân active.

## Abordări
1. **Fedora Kinoite + imagine proprie (aleasă):** interfață flexibilă, revenire ușoară.
2. Ubuntu modificat: mai cunoscut, mai greu de readus la o stare bună.
3. Windows modificat: compatibilitate totală, dar nu poate fi redistribuit legal.

## La alegerea constructorului
Unealta de construcție, numele, culorile, structura fișierelor.

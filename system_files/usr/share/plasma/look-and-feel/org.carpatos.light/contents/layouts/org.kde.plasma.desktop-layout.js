// Bara de sus: meniul aplicației, spații de lucru, pictograme de sistem, ceas, „Astăzi în România”, tema regiunii
var sus = new Panel;
sus.location = "top";
sus.height = Math.round(gridUnit * 2.2);
sus.floating = true;
sus.addWidget("org.kde.plasma.appmenu");
sus.addWidget("org.kde.plasma.panelspacer");
sus.addWidget("org.kde.plasma.pager");
sus.addWidget("org.kde.plasma.systemtray");
sus.addWidget("org.kde.plasma.digitalclock");
sus.addWidget("org.carpatos.astazi");
sus.addWidget("org.carpatos.regiuni");

// Dock: meniu Start, aplicații, căutare
var dock = new Panel;
dock.location = "bottom";
dock.height = Math.round(gridUnit * 3.5);
dock.alignment = "center";
dock.lengthMode = "fit";
dock.floating = true;

var start = dock.addWidget("org.kde.plasma.kickoff");
start.currentConfigGroup = ["General"];
start.writeConfig("icon", "carpatos");
start.currentConfigGroup = ["Shortcuts"];
start.writeConfig("global", "Alt+F1");
start.globalShortcut = "Alt+F1";

var aplicatii = dock.addWidget("org.kde.plasma.icontasks");
aplicatii.currentConfigGroup = ["General"];
aplicatii.writeConfig("launchers", [
    "preferred://filemanager",
    "preferred://browser",
    "applications:carpatos-m365.desktop",
    "applications:carpatos-teams.desktop",
    "applications:org.kde.discover.desktop",
    "applications:systemsettings.desktop",
    "applications:carpatos-cautare.desktop"
]);

var ecrane = desktopsForActivity(currentActivity());
for (var i = 0; i < ecrane.length; i++) {
    ecrane[i].wallpaperPlugin = "org.kde.image";
    ecrane[i].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    ecrane[i].writeConfig("Image", "file:///usr/share/wallpapers/CarpatOS/");
}

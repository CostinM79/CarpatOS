// Barele plutitoare și cele două widgeturi noi; nu dublează nimic la o a doua rulare.
var bare = panels();
for (var i = 0; i < bare.length; i++) {
    var b = bare[i];
    if (b.location === "top") {
        b.floating = true;
        b.height = Math.round(gridUnit * 2.2);
        var noi = ["org.carpatos.astazi", "org.carpatos.regiuni"];
        for (var k = 0; k < noi.length; k++) {
            if (b.widgets(noi[k]).length === 0) { b.addWidget(noi[k]); }
        }
    } else if (b.location === "bottom") {
        b.floating = true;
        b.height = Math.round(gridUnit * 3.5);
    }
}

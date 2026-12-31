import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PC3
import org.kde.plasma.plasma5support as P5
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: root
    property var d: ({ orase: [], zile: [] })
    readonly property string comanda: "/usr/local/libexec/carpatos/astazi"
    toolTipMainText: "Astăzi în România"
    toolTipSubText: d.azi || d.urmeaza || ""

    P5.DataSource {
        id: ex
        engine: "executable"
        onNewData: (sursa, date) => {
            disconnectSource(sursa);
            if (sursa === root.comanda) {
                try { root.d = JSON.parse(date["stdout"]); } catch (e) { console.warn("astazi:", e); }
            } else {
                connectSource(root.comanda);
            }
        }
    }
    Timer { interval: 600000; running: true; repeat: true; triggeredOnStart: true; onTriggered: ex.connectSource(root.comanda) }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: rand.implicitWidth + Kirigami.Units.smallSpacing * 2
        onClicked: root.expanded = !root.expanded
        RowLayout {
            id: rand
            anchors.centerIn: parent
            height: parent.height
            spacing: Kirigami.Units.smallSpacing
            Kirigami.Icon {
                source: root.d.pictograma || "weather-clear"
                Layout.preferredWidth: Math.min(rand.height, Kirigami.Units.iconSizes.smallMedium)
                Layout.preferredHeight: Layout.preferredWidth
            }
            PC3.Label { text: root.d.grade !== undefined ? root.d.grade + "°" : "Azi" }
        }
    }

    fullRepresentation: ColumnLayout {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 19
        Layout.minimumWidth: Kirigami.Units.gridUnit * 17
        Layout.minimumHeight: implicitHeight
        spacing: Kirigami.Units.largeSpacing
        Kirigami.Heading { level: 2; text: "Astăzi în România"; Layout.fillWidth: true }
        PC3.Label { text: root.d.data || ""; Layout.fillWidth: true }
        RowLayout {
            Layout.fillWidth: true
            visible: root.d.grade !== undefined
            Kirigami.Icon { source: root.d.pictograma || ""; Layout.preferredWidth: Kirigami.Units.iconSizes.huge; Layout.preferredHeight: Kirigami.Units.iconSizes.huge }
            Kirigami.Heading { level: 1; text: (root.d.grade ?? "") + "°" }
            PC3.Label { text: root.d.text || ""; Layout.fillWidth: true; wrapMode: Text.Wrap }
        }
        RowLayout {
            Layout.fillWidth: true
            visible: root.d.zile.length > 0
            Repeater {
                model: root.d.zile
                ColumnLayout {
                    required property var modelData
                    Layout.fillWidth: true
                    PC3.Label { text: modelData.zi; Layout.alignment: Qt.AlignHCenter }
                    Kirigami.Icon { source: modelData.pictograma; Layout.alignment: Qt.AlignHCenter; Layout.preferredWidth: Kirigami.Units.iconSizes.medium; Layout.preferredHeight: Kirigami.Units.iconSizes.medium }
                    PC3.Label { text: modelData.max + "° / " + modelData.min + "°"; Layout.alignment: Qt.AlignHCenter }
                }
            }
        }
        PC3.Label { visible: !!root.d.oras && root.d.grade === undefined; text: "Vremea nu e disponibilă acum."; Layout.fillWidth: true }
        PC3.ComboBox {
            Layout.fillWidth: true
            model: root.d.orase
            currentIndex: root.d.orase.indexOf(root.d.oras)
            displayText: root.d.oras || "Alege orașul pentru vreme"
            onActivated: index => ex.connectSource("/usr/local/bin/carpatos oras '" + root.d.orase[index] + "'")
        }
        Kirigami.Separator { Layout.fillWidth: true }
        Kirigami.Heading { level: 3; visible: !!root.d.azi; text: root.d.azi || ""; wrapMode: Text.Wrap; Layout.fillWidth: true }
        PC3.Label { text: root.d.urmeaza || ""; wrapMode: Text.Wrap; Layout.fillWidth: true }
        PC3.Label { text: "„" + (root.d.proverb || "") + "”"; font.italic: true; wrapMode: Text.Wrap; Layout.fillWidth: true }
        PC3.Label { text: "Vremea: Open-Meteo.com (CC BY 4.0)"; opacity: 0.7; font: Kirigami.Theme.smallFont; Layout.fillWidth: true }
    }
}

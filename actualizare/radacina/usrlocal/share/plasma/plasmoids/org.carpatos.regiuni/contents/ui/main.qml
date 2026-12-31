import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PC3
import org.kde.plasma.plasma5support as P5
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: root
    property string aleasa: "romania"
    readonly property string comanda: "/usr/local/bin/carpatos regiune"
    readonly property var regiuni: [
        { id: "romania", nume: "România", c1: "#B3202C", c2: "#D9A441" },
        { id: "maramures", nume: "Maramureș", c1: "#B80F2A", c2: "#2E6B3E" },
        { id: "bucovina", nume: "Bucovina", c1: "#2F6DAE", c2: "#D8A034" },
        { id: "ardeal", nume: "Ardeal", c1: "#8C1C24", c2: "#C9A24A" },
        { id: "oltenia", nume: "Oltenia", c1: "#C4501A", c2: "#F0B52A" },
        { id: "dobrogea", nume: "Dobrogea", c1: "#1F6F78", c2: "#EBC46A" },
        { id: "banat", nume: "Banat", c1: "#8E2466", c2: "#E7B93E" }
    ]
    readonly property var acum: regiuni.find(r => r.id === aleasa) || regiuni[0]
    toolTipMainText: "Tema regiunii"
    toolTipSubText: acum.nume

    P5.DataSource {
        id: ex
        engine: "executable"
        onNewData: (sursa, date) => {
            disconnectSource(sursa);
            if (sursa === root.comanda) {
                root.aleasa = date["stdout"].trim() || "romania";
            }
        }
    }
    // Culoarea se schimbă și când regiunea e aleasă din Konsole
    readonly property color accent: Kirigami.Theme.highlightColor
    onAccentChanged: ex.connectSource(comanda)
    Component.onCompleted: ex.connectSource(comanda)
    onExpandedChanged: if (expanded) ex.connectSource(comanda)

    component Cerc: Rectangle {
        id: cerc
        property var reg
        property bool ales: false
        radius: width / 2
        color: reg.c1
        border.color: ales ? Kirigami.Theme.textColor : reg.c2
        border.width: Math.max(2, width / 12)
        Rectangle { anchors.centerIn: parent; width: parent.width * 0.4; height: width; radius: width / 2; color: cerc.reg.c2 }
    }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: height
        onClicked: root.expanded = !root.expanded
        Cerc { anchors.centerIn: parent; width: Math.min(parent.height, parent.width, Kirigami.Units.iconSizes.smallMedium); height: width; reg: root.acum }
    }

    fullRepresentation: ColumnLayout {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 21
        Layout.minimumHeight: implicitHeight
        spacing: Kirigami.Units.largeSpacing
        Kirigami.Heading { level: 2; text: "Tema regiunii"; Layout.fillWidth: true }
        GridLayout {
            columns: 4
            Layout.fillWidth: true
            Repeater {
                model: root.regiuni
                PC3.ToolButton {
                    id: buton
                    required property var modelData
                    readonly property bool ales: root.aleasa === modelData.id
                    Layout.fillWidth: true
                    Layout.preferredWidth: 1
                    Accessible.name: modelData.nume
                    onClicked: { root.aleasa = modelData.id; ex.connectSource(root.comanda + " " + modelData.id) }
                    contentItem: ColumnLayout {
                        Cerc { reg: buton.modelData; ales: buton.ales; Layout.alignment: Qt.AlignHCenter; Layout.preferredWidth: Kirigami.Units.iconSizes.large; Layout.preferredHeight: Kirigami.Units.iconSizes.large }
                        PC3.Label { text: buton.modelData.nume; font.underline: buton.ales; Layout.alignment: Qt.AlignHCenter }
                    }
                }
            }
        }
    }
}

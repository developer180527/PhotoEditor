import QtQuick
import QtQuick.Layouts

Item {
    width: parent.width
    height: 40

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 15
        anchors.rightMargin: 15

        Text {
            text: model.name
            color: "#AAAAAA"
            font.pixelSize: 12
            Layout.preferredWidth: 80
        }

        Text {
            text: model.value
            color: "#666666"
            font.pixelSize: 12
            horizontalAlignment: Text.AlignRight
            Layout.fillWidth: true
        }
    }
}
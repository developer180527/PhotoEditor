import QtQuick
import QtQuick.Controls

Item {
    anchors.fill: parent

    Column {
        anchors.centerIn: parent
        spacing: 20

        Text {
            text: "Welcome to Photo Editor"
            color: "white"
            font.pixelSize: 32
            font.bold: true
            horizontalAlignment: Text.AlignHCenter
        }

        Button {
            text: "Open Editor Mode"
            width: 200
            height: 50
            // Calls the Python Slot to switch the mode
            onClicked: appState.setMode("editor")
        }
    }
}
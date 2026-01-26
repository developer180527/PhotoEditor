import QtQuick
import QtQuick.Controls

Window {
    id: root
    width: 1100
    height: 750
    visible: true
    color: "transparent"

    Rectangle {
        id: background
        anchors.fill: parent
        color: "#161616" 
        radius: 12

        // THE VIEW SWITCHER
        // This component dynamically loads the correct page based on Python logic
        Loader {
            id: mainLoader
            anchors.fill: parent
            // Binds to the currentMode property in your Python AppState class
            source: appState.currentMode 
        }
    }
}
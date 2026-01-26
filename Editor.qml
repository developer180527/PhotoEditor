import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Item {
    anchors.fill: parent

    // --- Left Sidebar ---
    Rectangle {
        id: sidebar
        width: 280
        anchors.right: parent.right
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        color: "#212121"

        SplitView {
            anchors.fill: parent
            orientation: Qt.Vertical

            // Properties Section
            Rectangle {
                SplitView.minimumHeight: 200
                SplitView.fillHeight: true
                color: "transparent"
                ColumnLayout {
                    anchors.fill: parent
                    spacing: 0
                    Item { Layout.preferredHeight: 45; Layout.fillWidth: true } 
                    SidebarHeader { headerText: "PROPERTIES" }
                    ListView {
                        Layout.fillWidth: true; Layout.fillHeight: true; clip: true
                        model: ListModel {
                            ListElement { name: "Opacity"; value: "100%" }
                            ListElement { name: "Contrast"; value: "0" }
                            ListElement { name: "Exposure"; value: "+0.5" }
                        }
                        delegate: PropertyDelegate {} // Must exist as PropertyDelegate.qml
                    }
                }
            }

            // Layers Section
            Rectangle {
                SplitView.minimumHeight: 150
                SplitView.preferredHeight: 300
                color: "transparent"
                ColumnLayout {
                    anchors.fill: parent
                    spacing: 0
                    SidebarHeader { headerText: "LAYERS" }
                    Rectangle {
                        Layout.fillWidth: true; Layout.fillHeight: true; color: "#1a1a1a"
                        Text { text: "Layer 0 (Background)"; color: "#555555"; anchors.centerIn: parent }
                    }
                }
            }
        }
    }

    // --- Image Canvas ---
    Rectangle {
        anchors.left: sidebar.right
        anchors.right: parent.right
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        color: "transparent"
        Text {
            text: "IMAGE CANVAS"
            anchors.centerIn: parent
            color: "#333333"
            font.bold: true
        }
    }
}
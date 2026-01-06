import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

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

        // --- Left Sidebar (Full Height) ---
        Rectangle {
            id: sidebar
            width: 280
            anchors.right: parent.right   // Fixed: Anchored to the LEFT
            anchors.top: parent.top      // Fixed: No top margin, goes full to top
            anchors.bottom: parent.bottom
            color: "#212121"

            SplitView {
                anchors.fill: parent
                orientation: Qt.Vertical

                // Section 1: Properties
                Rectangle {
                    SplitView.minimumHeight: 200
                    SplitView.fillHeight: true
                    color: "transparent"

                    ColumnLayout {
                        anchors.fill: parent
                        spacing: 0
                        
                        // This spacer clears the traffic lights without breaking the sidebar background
                        Item { Layout.preferredHeight: 45; Layout.fillWidth: true } 

                        SidebarHeader { headerText: "PROPERTIES" }
                        ListView {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            clip: true
                            model: ListModel {
                                ListElement { name: "Opacity"; value: "100%" }
                                ListElement { name: "Contrast"; value: "0" }
                                ListElement { name: "Exposure"; value: "+0.5" }
                            }
                            delegate: PropertyDelegate {}
                        }
                    }
                }

                // Section 2: Layers
                Rectangle {
                    SplitView.minimumHeight: 150
                    SplitView.preferredHeight: 300
                    color: "transparent"

                    ColumnLayout {
                        anchors.fill: parent
                        spacing: 0
                        SidebarHeader { headerText: "LAYERS" }
                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            color: "#1a1a1a"
                            Text { 
                                text: "Layer 0 (Background)"
                                color: "#555555"
                                anchors.centerIn: parent 
                            }
                        }
                    }
                }
            }
        }
        
        // --- Main Editor Canvas Area ---
        Rectangle {
            id: canvasArea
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
}
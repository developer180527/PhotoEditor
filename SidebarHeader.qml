import QtQuick

Text {
    property string headerText: ""
    text: headerText
    width: parent.width
    height: 30
    color: "#666666"
    font.pixelSize: 10
    font.bold: true
    font.letterSpacing: 1.5
    verticalAlignment: Text.AlignVCenter
    leftPadding: 15
}
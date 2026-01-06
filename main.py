import os
import sys
import ctypes
from PySide6.QtGui import QGuiApplication, QSurfaceFormat
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QUrl, Slot, QObject

# 1. Native Bridge Logic
class WindowManager(QObject):
    def __init__(self):
        super().__init__()
        self._window = None

    def set_window(self, window):
        self._window = window

    @Slot()
    def closeWindow(self):
        if self._window: self._window.close()

def run():
    # 2. Hardware transparency is REQUIRED for custom QML backgrounds
    fmt = QSurfaceFormat()
    fmt.setAlphaBufferSize(8)
    QSurfaceFormat.setDefaultFormat(fmt)

    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()

    # 3. Load the native Swift binary
    base_dir = os.path.dirname(os.path.abspath(__file__))
    lib_path = os.path.join(base_dir, "macos", "libwindowbridge.dylib")
    
    try:
        swift_lib = ctypes.CDLL(lib_path)
    except Exception as e:
        print(f"FATAL: Run 'swiftc -emit-library...' first.\n{e}")
        sys.exit(-1)

    # 4. Context setup
    win_manager = WindowManager()
    engine.rootContext().setContextProperty("winManager", win_manager)

    # 5. Load UI
    qml_path = os.path.join(base_dir, "ui.qml")
    engine.load(QUrl.fromLocalFile(qml_path))

    if not engine.rootObjects():
        sys.exit(-1)

    # 6. Swift Window Ownership
    qml_window = engine.rootObjects()[0]
    win_manager.set_window(qml_window)
    
    # Send the raw winId pointer to our simplified Swift engine
    window_ptr = qml_window.winId()
    swift_lib.setup_pro_window(ctypes.c_void_p(window_ptr))

    sys.exit(app.exec())

if __name__ == "__main__":
    run()
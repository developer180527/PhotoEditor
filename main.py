import os
import sys
import ctypes
from PySide6.QtGui import QGuiApplication, QSurfaceFormat
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QUrl, Slot, QObject, Property, Signal

# 1. Native Window Bridge Logic
class WindowManager(QObject):
    def __init__(self):
        super().__init__()
        self._window = None

    def set_window(self, window):
        self._window = window

    @Slot()
    def closeWindow(self):
        if self._window: self._window.close()

# 2. App State Logic for Mode Switching
class AppState(QObject):
    modeChanged = Signal()

    def __init__(self):
        super().__init__()
        # Start in launcher mode by default
        self._mode = "Launcher.qml" 

    @Property(str, notify=modeChanged)
    def currentMode(self):
        return self._mode

    @Slot(str)
    def setMode(self, mode_name):
        # Maps user-friendly names to your QML filenames
        mapping = {
            "launcher": "Launcher.qml",
            "editor": "Editor.qml"
        }
        new_file = mapping.get(mode_name, "Launcher.qml")
        
        if self._mode != new_file:
            self._mode = new_file
            self.modeChanged.emit()
            print(f"App Mode Switched to: {mode_name}")

def run():
    # 3. Hardware transparency setup
    fmt = QSurfaceFormat()
    fmt.setAlphaBufferSize(8)
    QSurfaceFormat.setDefaultFormat(fmt)

    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()

    # 4. Path Management & Component Discovery
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # CRITICAL: This allows QML to find your custom .qml types and sub-pages
    engine.addImportPath(base_dir)

    # 5. Load the native Swift binary
    lib_path = os.path.join(base_dir, "macos", "libwindowbridge.dylib")
    
    if not os.path.exists(lib_path):
        print(f"FATAL: {lib_path} not found. Run 'swiftc -emit-library...' first.")
        sys.exit(-1)
        
    try:
        swift_lib = ctypes.CDLL(lib_path)
    except Exception as e:
        print(f"FATAL: Could not load Swift library: {e}")
        sys.exit(-1)

    # 6. Context setup: Expose managers to QML
    win_manager = WindowManager()
    app_state = AppState()
    
    engine.rootContext().setContextProperty("winManager", win_manager)
    engine.rootContext().setContextProperty("appState", app_state)

    # 7. Load the Shell UI (ui.qml)
    qml_path = os.path.join(base_dir, "ui.qml")
    engine.load(QUrl.fromLocalFile(qml_path))

    if not engine.rootObjects():
        sys.exit(-1)

    # 8. Swift Window Ownership
    qml_window = engine.rootObjects()[0]
    win_manager.set_window(qml_window)
    
    # Hand over native control to Swift
    window_ptr = qml_window.winId()
    swift_lib.setup_pro_window(ctypes.c_void_p(window_ptr))

    sys.exit(app.exec())

if __name__ == "__main__":
    run()
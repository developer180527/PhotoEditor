import ctypes
import os

# Load the compiled Swift library
lib_path = os.path.join(os.path.dirname(__file__), "libwindowbridge.dylib")
window_lib = ctypes.CDLL(lib_path)

def apply_swift_magic(qml_window):
    # winId() returns the raw memory address (pointer)
    ptr = qml_window.winId()
    
    # Call the Swift function we defined with @_cdecl
    window_lib.setup_pro_window(ctypes.c_void_p(ptr))
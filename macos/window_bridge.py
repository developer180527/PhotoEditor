import objc
from AppKit import (NSView, NSWindow, NSWindowTitleVisibilityHidden, 
                    NSWindowStyleMaskFullSizeContentView, NSWindowCloseButton,
                    NSWindowMiniaturizeButton, NSWindowZoomButton,
                    NSNotificationCenter, NSWindowDidResizeNotification)
from Foundation import NSObject

from ctypes import c_void_p

# Global reference to prevent Python's garbage collector from killing the observer
_observer = None

class WindowObserver(NSObject):
    def initWithWindow_(self, window):
        self = objc.super(WindowObserver, self).init()
        if self:
            self.window = window
        return self

    def windowDidResize_(self, notification):
        # Re-apply the offset every time the window is resized
        apply_button_offset(self.window)

def apply_button_offset(ns_window):
    """Core logic to shift buttons 12px right and 12px down."""
    buttons = [
        ns_window.standardWindowButton_(NSWindowCloseButton),
        ns_window.standardWindowButton_(NSWindowMiniaturizeButton),
        ns_window.standardWindowButton_(NSWindowZoomButton)
    ]
    
    for button in buttons:
        if button:
            frame = button.frame()
            # AppKit Y-axis starts from the bottom
            # X = 12px from left, Y = window_height - 12px - button_height
            frame.origin.x = 12 
            frame.origin.y = ns_window.frame().size.height - 12 - frame.size.height
            button.setFrameOrigin_(frame.origin)

def setup_native_mac_window(qml_window):
    global _observer
    view_ptr = qml_window.winId()
    ns_view = objc.objc_object(c_void_p=c_void_p(view_ptr))
    if not ns_view:
        return
    ns_window = ns_view.window()
    if not ns_window:
        return
    # 1. Standard Native Pro-App setup
    ns_window.setStyleMask_(ns_window.styleMask() | NSWindowStyleMaskFullSizeContentView)
    ns_window.setTitlebarAppearsTransparent_(True)
    ns_window.setTitleVisibility_(NSWindowTitleVisibilityHidden)
    ns_window.setMovableByWindowBackground_(True)

    # 2. Initial offset apply
    apply_button_offset(ns_window)

    # 3. Register the Resize Observer
    _observer = WindowObserver.alloc().initWithWindow_(ns_window)
    NSNotificationCenter.defaultCenter().addObserver_selector_name_object_(
        _observer,
        "windowDidResize:",
        NSWindowDidResizeNotification,
        ns_window
    )
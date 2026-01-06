import AppKit
import Foundation

@_cdecl("setup_pro_window")
public func setup_pro_window(_ viewPtr: UnsafeMutableRawPointer) {
    // Cast the Qt pointer to a native NSView
    let nsView = Unmanaged<NSView>.fromOpaque(viewPtr).takeUnretainedValue()
    
    DispatchQueue.main.async {
        // Find the native window
        guard let nsWindow = nsView.window else { return }
        
        // 1. Remove the native title bar area
        nsWindow.styleMask.insert(.fullSizeContentView)
        nsWindow.titlebarAppearsTransparent = true
        nsWindow.titleVisibility = .hidden
        
        // 2. Allow dragging by clicking any empty QML space
        nsWindow.isMovableByWindowBackground = false
        
        // 3. REMOVE ALL NATIVE EFFECTS
        // Setting background to clear ensures the native layer is invisible.
        nsWindow.backgroundColor = .clear
        nsWindow.isOpaque = false
    }
}
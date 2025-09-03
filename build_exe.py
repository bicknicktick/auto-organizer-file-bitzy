#!/usr/bin/env python3
"""
Build script for creating Windows executable
Developed by E.BITZY.ID
"""

import PyInstaller.__main__
import os
import sys

def build_exe():
    """Build Windows executable using PyInstaller"""
    
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_script = os.path.join(script_dir, 'auto-organizer-file-bitzy.id.py')
    
    # PyInstaller arguments
    args = [
        '--onefile',  # Create a single executable file
        '--windowed',  # Hide console window (GUI app)
        '--name=AutoFileOrganizer-BITZY',  # Executable name
        '--icon=NONE',  # No icon for now
        '--add-data=README.md:.',  # Include README (Linux/Mac syntax)
        '--hidden-import=tkinter',  # Ensure tkinter is included
        '--hidden-import=watchdog',  # Ensure watchdog is included
        '--clean',  # Clean PyInstaller cache
        '--noconfirm',  # Overwrite output without confirmation
        main_script
    ]
    
    print("Building Windows executable...")
    print(f"Source file: {main_script}")
    
    # Run PyInstaller
    PyInstaller.__main__.run(args)
    
    print("\nBuild completed!")
    print("Executable location: dist/AutoFileOrganizer-BITZY.exe")

if __name__ == "__main__":
    build_exe()

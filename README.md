# Auto File Organizer - E.BITZY.ID

🚀 **Automatic file organization tool with GUI interface**

Developed by **E.BITZY.ID**

## Features

- **Automatic File Organization**: Sorts files by type into organized folders
- **Real-time Monitoring**: Watches for new files and organizes them instantly
- **GUI Interface**: Easy-to-use graphical interface
- **Background Operation**: Runs continuously in the background
- **Multiple File Types**: Supports documents, images, videos, music, archives, code files, and more

## File Categories

The organizer automatically creates folders and sorts files:

- **📄 Documents** (`.DOCUMENTS/`): PDF, DOCX, TXT, XLSX, PPTX
- **🖼️ Images** (`.IMAGES/`): JPG, PNG, GIF, BMP, SVG
- **🎥 Videos** (`.VIDEOS/`): MP4, AVI, MOV, MKV, WMV
- **🎵 Music** (`.MUSIC/`): MP3, WAV, OGG, FLAC
- **📦 Archives** (`.ARCHIVES/`): ZIP, RAR, 7Z, TAR, GZ
- **⚙️ Executables** (`.EXECUTABLES/`): EXE, MSI, DMG
- **💻 Code** (`.CODE/`): PY, JS, HTML, CSS, JAVA, CPP
- **📁 Others** (`.OTHERS/`): Any other file types

## Installation

### Option 1: Windows Executable (Recommended for Windows users)
1. **Download the ready-to-use executable:**
   - Download `AutoFileOrganizer-BITZY-Windows.zip`
   - Extract the ZIP file
   - Double-click `AutoFileOrganizer-BITZY.exe` to run
   - **No Python installation required!**

### Option 2: Python Source Code
1. **Clone the repository:**
   ```bash
   git clone https://github.com/bicknicktick
   ```

2. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install watchdog
   ```

## Usage

1. **Run the application:**
   ```bash
   python3 auto-organizer-file-bitzy.id.py
   ```

2. **Using the GUI:**
   - Click **"Browse..."** to select the folder you want to organize
   - Click **"Start Monitoring"** to begin automatic file organization
   - View real-time activity in the log area
   - Click **"Stop Monitoring"** to pause organization

## How It Works

1. **Initial Organization**: When you start monitoring, existing files are organized immediately
2. **Real-time Monitoring**: The tool watches for new files added to the folder
3. **Automatic Sorting**: Files are moved to appropriate category folders based on their extensions
4. **Conflict Resolution**: Duplicate filenames are handled automatically with numbering

## Requirements

- Python 3.6+
- tkinter (usually included with Python)
- watchdog library

## Screenshots

The application features a clean, modern GUI with:
- Folder selection interface
- Real-time status display
- Activity logging
- Developer branding

## License

This project is open source and available under the MIT License.

## Developer

**E.BITZY.ID**
- GitHub: https://github.com/bicknicktick
- Website: https://e.bitzy.id

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter any issues or have suggestions, please open an issue on GitHub.

---

⭐ **Star this repository if you find it useful!**

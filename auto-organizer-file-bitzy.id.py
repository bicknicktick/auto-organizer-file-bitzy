#!/usr/bin/env python3
"""
Auto File Organizer - Automatic file organization tool
Developed by E.BITZY.ID
GitHub: https://github.com/ebitzy/auto-organizer-file-bitzy

This tool automatically organizes files in a specified folder by their types.
It runs in the background and monitors for new files to organize them automatically.
"""

import os
import time
import shutil
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import threading
import logging
from pathlib import Path

class FileOrganizer(FileSystemEventHandler):
    def __init__(self, watch_path):
        self.watch_path = watch_path
        self.setup_folders()
        logging.basicConfig(level=logging.INFO,
                          format='%(asctime)s - %(message)s',
                          datefmt='%Y-%m-%d %H:%M:%S')

    def setup_folders(self):
        # Common file types and their folders
        self.file_types = {
            'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
            'Videos': ['.mp4', '.avi', '.mov', '.mkv', '.wmv'],
            'Music': ['.mp3', '.wav', '.ogg', '.flac'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'Executables': ['.exe', '.msi', '.dmg'],
            'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h']
        }
        
        # Create folders if they don't exist
        for folder in self.file_types.keys():
            folder_path = os.path.join(self.watch_path, f".{folder.upper()}")
            os.makedirs(folder_path, exist_ok=True)

    def on_created(self, event):
        if not event.is_directory:
            self.organize_file(event.src_path)

    def organize_file(self, file_path):
        try:
            file_name = os.path.basename(file_path)
            file_ext = os.path.splitext(file_name)[1].lower()
            file_dir = os.path.dirname(file_path)
            
            # Skip if the file is in a hidden folder
            if any(part.startswith('.') for part in file_path.split(os.sep)):
                return
                
            # Find the appropriate folder for the file type
            dest_folder = None
            for folder, extensions in self.file_types.items():
                if file_ext in extensions:
                    dest_folder = f".{folder.upper()}"
                    break
            
            # If file type not in our mapping, put in "Others" folder
            if not dest_folder:
                dest_folder = ".OTHERS"
                os.makedirs(os.path.join(self.watch_path, dest_folder), exist_ok=True)
            
            # Move the file
            dest_path = os.path.join(self.watch_path, dest_folder, file_name)
            
            # Handle file name conflicts
            counter = 1
            while os.path.exists(dest_path):
                name, ext = os.path.splitext(file_name)
                dest_path = os.path.join(self.watch_path, dest_folder, f"{name}_{counter}{ext}")
                counter += 1
            
            shutil.move(file_path, dest_path)
            logging.info(f"Moved {file_name} to {dest_folder}/")
            
        except Exception as e:
            logging.error(f"Error organizing {file_path}: {str(e)}")

class AutoOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto File Organizer - Developed by E.BITZY.ID")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        
        self.watch_path = ""
        self.observer = None
        self.running = False
        
        # Define file types at class level
        self.file_types = {
            'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
            'Videos': ['.mp4', '.avi', '.mov', '.mkv', '.wmv'],
            'Music': ['.mp3', '.wav', '.ogg', '.flac'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'Executables': ['.exe', '.msi', '.dmg'],
            'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h']
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Developer watermark
        watermark_frame = ttk.Frame(main_frame)
        watermark_frame.pack(fill=tk.X, pady=(0, 15))
        
        watermark_label = ttk.Label(watermark_frame, text="🚀 Auto File Organizer", 
                                   font=("Arial", 14, "bold"))
        watermark_label.pack(side=tk.LEFT)
        
        developer_label = ttk.Label(watermark_frame, text="Developed by E.BITZY.ID", 
                                   font=("Arial", 9), foreground="gray")
        developer_label.pack(side=tk.RIGHT)
        
        # Separator
        separator = ttk.Separator(main_frame, orient='horizontal')
        separator.pack(fill=tk.X, pady=(0, 15))
        
        # Folder selection
        ttk.Label(main_frame, text="Target Folder:").pack(anchor=tk.W, pady=(0, 5))
        
        folder_frame = ttk.Frame(main_frame)
        folder_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.folder_var = tk.StringVar()
        self.folder_entry = ttk.Entry(folder_frame, textvariable=self.folder_var, width=40)
        self.folder_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        browse_btn = ttk.Button(folder_frame, text="Browse...", command=self.browse_folder)
        browse_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # Status
        self.status_var = tk.StringVar(value="Status: Not running")
        ttk.Label(main_frame, textvariable=self.status_var).pack(anchor=tk.W, pady=(0, 20))
        
        # Start/Stop button
        self.toggle_btn = ttk.Button(main_frame, text="Start Monitoring", command=self.toggle_monitoring)
        self.toggle_btn.pack(pady=10)
        
        # Log area
        ttk.Label(main_frame, text="Activity Log:").pack(anchor=tk.W)
        
        log_frame = ttk.Frame(main_frame)
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        self.log_text = tk.Text(log_frame, height=8, wrap=tk.WORD)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_text.config(yscrollcommand=scrollbar.set)
        
        # Redirect logging to the text widget
        class TextHandler(logging.Handler):
            def __init__(self, text_widget):
                super().__init__()
                self.text_widget = text_widget
            
            def emit(self, record):
                msg = self.format(record)
                self.text_widget.insert(tk.END, msg + '\n')
                self.text_widget.see(tk.END)
        
        text_handler = TextHandler(self.log_text)
        text_handler.setFormatter(logging.Formatter('%(asctime)s - %(message)s', '%H:%M:%S'))
        logging.getLogger().addHandler(text_handler)
        
    def browse_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.folder_var.set(folder_selected)
            if self.running:
                self.stop_monitoring()
                self.start_monitoring()
        
    def toggle_monitoring(self):
        if not self.running:
            self.start_monitoring()
        else:
            self.stop_monitoring()
    
    def start_monitoring(self):
        self.watch_path = self.folder_var.get()
        
        if not self.watch_path:
            messagebox.showerror("Error", "Please select a folder to monitor")
            return
        
        if not os.path.exists(self.watch_path):
            messagebox.showerror("Error", "Selected folder does not exist")
            return
        
        try:
            self.running = True
            self.status_var.set(f"Status: Monitoring {self.watch_path}")
            self.toggle_btn.config(text="Stop Monitoring")
            
            # Set up the observer
            event_handler = FileOrganizer(self.watch_path)
            self.observer = Observer()
            self.observer.schedule(event_handler, self.watch_path, recursive=False)
            
            # Start the observer in a separate thread
            self.observer_thread = threading.Thread(target=self.observer.start, daemon=True)
            self.observer_thread.start()
            
            # Organize existing files
            self.organize_existing_files()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start monitoring: {str(e)}")
            self.running = False
            self.status_var.set("Status: Error")
            self.toggle_btn.config(text="Start Monitoring")
    
    def stop_monitoring(self):
        if self.observer:
            self.observer.stop()
            self.observer.join()
            self.observer = None
        
        self.running = False
        self.status_var.set("Status: Not running")
        self.toggle_btn.config(text="Start Monitoring")
    
    def organize_existing_files(self):
        if not self.watch_path:
            return
            
        for root, _, files in os.walk(self.watch_path):
            # Skip hidden directories
            if any(part.startswith('.') for part in Path(root).parts if part != os.path.curdir):
                continue
                
            for file in files:
                file_path = os.path.join(root, file)
                # Skip files in our organized folders
                if not any(folder in Path(root).parts for folder in [f".{f.upper()}" for f in self.file_types.keys()] + [".OTHERS"]):
                    self.organize_file(file_path)
    
    def organize_file(self, file_path):
        try:
            file_name = os.path.basename(file_path)
            file_ext = os.path.splitext(file_name)[1].lower()
            
            # Skip if the file is in a hidden folder
            if any(part.startswith('.') for part in Path(file_path).parts if part != os.path.curdir):
                return
                
            # Skip if it's our script file
            if file_path == os.path.abspath(__file__):
                return
                
            # Find the appropriate folder for the file type
            dest_folder = None
            for folder, extensions in self.file_types.items():
                if file_ext in extensions:
                    dest_folder = f".{folder.upper()}"
                    break
            
            # If file type not in our mapping, put in "Others" folder
            if not dest_folder:
                dest_folder = ".OTHERS"
                os.makedirs(os.path.join(self.watch_path, dest_folder), exist_ok=True)
            
            # Move the file
            dest_path = os.path.join(self.watch_path, dest_folder, file_name)
            
            # Skip if already in the right place
            if os.path.dirname(file_path) == os.path.join(self.watch_path, dest_folder):
                return
            
            # Handle file name conflicts
            counter = 1
            while os.path.exists(dest_path):
                name, ext = os.path.splitext(file_name)
                dest_path = os.path.join(self.watch_path, dest_folder, f"{name}_{counter}{ext}")
                counter += 1
            
            shutil.move(file_path, dest_path)
            logging.info(f"Organized: {file_name} → {dest_folder}/")
            
        except Exception as e:
            logging.error(f"Error organizing {file_path}: {str(e)}")
    
    def on_closing(self):
        self.stop_monitoring()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoOrganizerApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()
import os
import shutil

# 📁 Folder you want to organize
path = r"C:\Users\Admin\OneDrive\Documents\bee"  # replace with your folder path

# 🗂️ File categories
file_types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'Documents': ['.pdf', '.docx', '.txt', '.pptx'],
    'Videos': ['.mp4', '.mkv', '.mov'],
    'Music': ['.mp3', '.wav'],
    'Archives': ['.zip', '.rar', '.7z'],
    'Programs': ['.exe', '.msi'],
    'Ppt': ['.ppt', '.pptx']
}

for filename in os.listdir(path):
    file_path = os.path.join(path, filename)
    if os.path.isfile(file_path):
        ext = os.path.splitext(filename)[1].lower()
        for folder, extensions in file_types.items():
            if ext in extensions:
                folder_path = os.path.join(path, folder)
                os.makedirs(folder_path, exist_ok=True)
                shutil.move(file_path, folder_path)
                print(f"Moved: {filename} → {folder}")
                break

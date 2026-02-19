import os
import shutil

def organize_files(path):
    if not os.path.exists(path):
        return "❌ Folder not found"

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            ext = file.split('.')[-1].lower()

            if ext in ['jpg', 'png', 'jpeg']:
                folder = 'Images'
            elif ext in ['pdf', 'docx', 'txt']:
                folder = 'Documents'
            elif ext in ['mp4', 'mkv']:
                folder = 'Videos'
            else:
                folder = 'Others'

            os.makedirs(os.path.join(path, folder), exist_ok=True)
            shutil.move(file_path, os.path.join(path, folder, file))

    return "✅ Files organized successfully"
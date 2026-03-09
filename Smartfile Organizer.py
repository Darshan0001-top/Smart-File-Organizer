import os
import shutil

directiory = os.path.join(os.path.expanduser("~"),"Documents")

extensions = {
    ".jpg":"Images",
    ".png":"Images",
    ".gif":"Images",
    ".mp4":"Videos",
    ".mov":"Videos",
    ".doc":"Documents",
    ".pdf":"Documents",
    ".txt":"Documents",
    ".mp3":"Music",
    ".wav":"Music",
}
for filename in os.listdir(directiory):
    filepath = os.path.join(directiory, filename)
    if os.path.isfile(filepath):
        extension = os.path.splitext(filename)[1].lower()
        if extension in extensions:
           folder_name = extensions[extension]
            
           folder_path = os.path.join(directiory, folder_name)
           os.makedirs(folder_path, exist_ok=True)
           destination_path = os.path.join(folder_path,filename)
           shutil.move(filepath, os.path.join(folder_path, filename))
           print(f"Moved: {filename} to {folder_name}folder.")
        else:
           print(f"skipped{filename}.Unknown file extension.")
    else:
       print(f"skipped {filename}.It is a directiory.")
print("File organization completed.")
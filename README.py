Automatic File Organizer
A small Python tool that sorts files into category folders: `Documents`, `Images`, `Videos`, `Archives`, `Code`, and `Others`.
Requirements
Python 3.8 or newer
No third-party packages required
Usage
Preview the changes first. Preview is the default and does not move any files:
```powershell
python .\organizer.py
```
Apply the organization to your Downloads folder:
```powershell
python .\organizer.py --apply
```
Choose another folder:
```powershell
python .\organizer.py --directory "C:\Users\YourName\Desktop\TestFiles"
python .\organizer.py --directory "C:\Users\YourName\Desktop\TestFiles" --apply
```
Safety
Files are only moved when `--apply` is supplied.
The script only processes files directly inside the selected folder; it does not recursively enter subfolders.
Project folders and their `.git` directories are therefore left untouched.
Existing files are not overwritten. A numeric suffix is added when a destination filename already exists.
Back up important files before applying changes.
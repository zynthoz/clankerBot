import os
import sys
import win32com.client

# Paths
powershell_exe = "powershell.exe"
python_exe = "C:/Users/aaronlime/OneDrive/Desktop/Coding Projects/andrew/.venv/Scripts/python.exe"
working_dir = "C:/Users/aaronlime/OneDrive/Desktop/Coding Projects/andrew"
desktop = os.path.join(os.path.expanduser("~"), "OneDrive", "Desktop")
shortcut_path = os.path.join(desktop, "Assistant.lnk")

# The exact command that works in VSCode
powershell_command = f"cd '{working_dir}'; & '{python_exe}' 'assistant.py' --debug"

if not os.path.exists(desktop):
	print(f"Desktop path does not exist: {desktop}")
	sys.exit(1)

try:
	shell = win32com.client.Dispatch("WScript.Shell")
	shortcut = shell.CreateShortcut(shortcut_path)
	shortcut.TargetPath = powershell_exe
	shortcut.Arguments = f'-NoExit -Command "{powershell_command}"'
	shortcut.WorkingDirectory = working_dir
	shortcut.WindowStyle = 1
	shortcut.Description = "Launch Optimized AI Assistant"
	# shortcut.IconLocation = "C:/Path/To/Icon.ico"  # Optional: set a custom icon
	shortcut.Save()
	print(f"Shortcut created at: {shortcut_path}")
except Exception as e:
	print(f"Failed to create shortcut: {e}")
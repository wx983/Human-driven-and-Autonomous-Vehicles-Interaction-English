import zipfile
import os

# Define the folder path to compress and the target ZIP file path
folder_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'
zip_file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/All_excelData_of_All_drivers.zip'

# Create a ZIP file
with zipfile.ZipFile(zip_file_path, 'w') as zipf:
    # Walk through the folder
    for foldername, subfolders, filenames in os.walk(folder_path):
        for filename in filenames:
            # Ensure only the raw Excel files are processed
            if filename.endswith('.xlsx') and 'cut' not in filename and '开始' not in filename:
                # Create the full path of the file
                file_path = os.path.join(foldername, filename)
                # Add the file to the ZIP file
                zipf.write(file_path, os.path.relpath(file_path, folder_path))

print("All raw Excel files have been successfully compressed into the ZIP file.")

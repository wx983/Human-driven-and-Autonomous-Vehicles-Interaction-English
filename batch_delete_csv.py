import os

# Set the directory path
directory = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'

# Iterate over all files in the directory
for filename in os.listdir(directory):
    if filename.endswith('.csv'):
        file_path = os.path.join(directory, filename)
        os.remove(file_path)
        print(f"Deleted {file_path}")

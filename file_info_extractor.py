import os
import datetime

def get_file_info(directory="."):
    """
    Generate a list of dictionaries with information about files
    in the specified directory. Each dictionary contains:
    - File name
    - File size in bytes
    - File size in human-readable format
    - File extension/type
    - Last modified timestamp
    """
    files_info = []

    def human_readable_size(size):
        """Convert bytes to a human-readable string."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

    for file_name in os.listdir(directory):
        file_path = os.path.join(directory, file_name)

        if os.path.isfile(file_path):
            size_bytes = os.path.getsize(file_path)
            last_modified = datetime.datetime.fromtimestamp(os.path.getmtime(file_path))
            
            file_data = {
                "name": file_name,
                "size_bytes": size_bytes,
                "size_readable": human_readable_size(size_bytes),
                "type": os.path.splitext(file_name)[1] or "N/A",
                "last_modified": last_modified.strftime("%Y-%m-%d %H:%M:%S")
            }

            files_info.append(file_data)

    return files_info

# Collect file info from the current directory
files_info = get_file_info()

# Print results nicely
for file in files_info:
    print(file)

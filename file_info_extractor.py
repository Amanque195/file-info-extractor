import os
import datetime

def get_file_info(directory="."):
    """
    Generate a list of dictionaries containing detailed information about files
    in the given directory. Each dictionary contains:
    - file name
    - file size (bytes)
    - file size (human-readable)
    - file type/extension
    - last modified date
    """
    file_list = []

    for file_name in os.listdir(directory):
        file_path = os.path.join(directory, file_name)

        if os.path.isfile(file_path):
            size_bytes = os.path.getsize(file_path)
            
            # Convert size to human-readable format
            def human_readable_size(size):
                for unit in ['B','KB','MB','GB','TB']:
                    if size < 1024:
                        return f"{size:.2f} {unit}"
                    size /= 1024
            
            last_modified = datetime.datetime.fromtimestamp(os.path.getmtime(file_path))
            file_info = {
                "name": file_name,
                "size_bytes": size_bytes,
                "size_readable": human_readable_size(size_bytes),
                "type": os.path.splitext(file_name)[1] or "N/A",
                "last_modified": last_modified.strftime("%Y-%m-%d %H:%M:%S")
            }
            file_list.append(file_info)

    return file_list

# Get detailed file information in the current working directory
files_info = get_file_info()

# Print the list of dictionaries
for file in files_info:
    print(file)

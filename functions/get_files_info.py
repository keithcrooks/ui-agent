import os
from functions.get_absolute_path import get_absolute_path

def get_files_info(working_directory, directory="."):
    try:
        abs_path = get_absolute_path(working_directory, directory)

        if not os.path.isdir(abs_path):
            return f'Error: "{directory} is not a directory'
        
        files_info = []

        for entry in os.scandir(abs_path):
            files_info.append(
                f"- {entry.name}: file_size={os.path.getsize(entry.path)} bytes, is_dir={entry.is_dir()}",
            )

        return "\n".join(files_info)
    except Exception as e:
        return f"Error: {e}"

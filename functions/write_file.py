import os
from functions.get_absolute_path import get_absolute_path

def write_file(working_directory, file_path, content):
    try:
        abs_path = get_absolute_path(working_directory, file_path, 'write to')
        dir_path = os.path.dirname(abs_path)
        
        os.makedirs(dir_path, exist_ok=True)

        with open(abs_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

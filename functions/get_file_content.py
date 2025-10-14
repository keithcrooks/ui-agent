import os
from config import FILE_CHAR_LIMIT
from functions.get_absolute_path import get_absolute_path

def get_file_content(working_directory, file_path):
    try:
        abs_path = get_absolute_path(working_directory, file_path)

        if not os.path.isfile(abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_path, "r") as f:
            file_content_string = f.read(FILE_CHAR_LIMIT)

        if os.path.getsize(abs_path) > FILE_CHAR_LIMIT:
            file_content_string += f'[...File "{file_path}" truncated at {FILE_CHAR_LIMIT} characters]'

        return file_content_string
    except Exception as e:
        return f"Error: {e}"

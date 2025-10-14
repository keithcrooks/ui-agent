import os
from config import FILE_CHAR_LIMIT

def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)

        # return f"wd: {working_directory}, fi_p: {file_path}, ap: {abs_path}, fu_p: {full_path}"

        if not full_path.startswith(working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_path, "r") as f:
            file_content_string = f.read(FILE_CHAR_LIMIT)

        if os.path.getsize(abs_path) > FILE_CHAR_LIMIT:
            file_content_string += f'[...File "{file_path}" truncated at {FILE_CHAR_LIMIT} characters]'

        return file_content_string
    except Exception as e:
        return f"Error: {e}"

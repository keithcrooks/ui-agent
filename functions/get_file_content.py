import os
from google.genai import types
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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of the file in the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to get the contents from, relative to the working directory."
            ),
        },
    ),
)

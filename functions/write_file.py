import os
from google.genai import types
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

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to the file in the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write the contents to, relative to the working directory."
            ),
            "contents": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file in the specified path",
            ),
        },
    ),
)

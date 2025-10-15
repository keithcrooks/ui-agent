import os
import subprocess
from google.genai import types
from functions.get_absolute_path import get_absolute_path

def run_python_file(working_directory, file_path, args=None):
    args = args or []

    try:
        abs_path = get_absolute_path(working_directory, file_path, "execute")

        if not os.path.exists(abs_path):
            return f'Error: File "{file_path}" not found.'
        
        if not file_path.lower().strip().endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        completed_process = subprocess.run(
            ["python3", abs_path, *args],
            timeout=30,
            capture_output=True,
            cwd=working_directory,
        )

        stdout_text = completed_process.stdout.decode(errors="replace")
        stderr_text = completed_process.stderr.decode(errors="replace")

        if not stdout_text and not stderr_text:
            return "No output produced."

        output = f"STDOUT: {stdout_text}\nSTDERR: {stderr_text}"

        if completed_process.returncode != 0:
            output += f"\nProcess exited with code {completed_process.returncode}"

        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file at the specified path, constrained to the working directory. Arguments can (optionally) be provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the Python file to execute, relative to the working directory."
            ),
            # "args": types.Schema(
            #     type=types.Type.ARRAY,
            #     description="An optional list of arguments to pass to the Python script. Set to 'None' by default",
            # ),
        },
    ),
)

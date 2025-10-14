import os

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        
        if not full_path.startswith(working_directory):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(full_path):
            return f'Error: "{directory} is not a directory'
        
        files_info = []

        for entry in os.scandir(full_path):
            files_info.append(
                f"- {entry.name}: file_size={os.path.getsize(entry.path)} bytes, is_dir={entry.is_dir()}",
            )

        return "\n".join(files_info)
    except Exception as e:
        return f"Error: {e}"

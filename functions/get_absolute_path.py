import os

def get_absolute_path(working_directory, file_path, action='read from'):
    abs_working_dir = os.path.abspath(working_directory)
    abs_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    if os.path.commonpath([abs_working_dir, abs_path]) != abs_working_dir:
        raise Exception(f'Cannot {action} "{file_path}" as it is outside the permitted working directory')
    
    return abs_path

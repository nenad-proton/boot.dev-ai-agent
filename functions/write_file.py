import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="write_file",
    description="Write file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Write file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
         return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_dir) == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(os.path.dirname(target_dir), exist_ok=True)
    try:
        with open(target_dir, "w") as f:
            file_content_string = f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as error:
        return f"Error: {error}"
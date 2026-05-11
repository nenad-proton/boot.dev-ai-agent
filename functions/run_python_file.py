import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Run python file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
         return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(target_dir) == False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if file_path[ len(file_path) - 3 : ] != ".py":
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_dir]
    if args != None:
        command.extend(args)
    
    output = ""

    try:
        running_command = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_directory)
        if running_command.returncode != 0:
            output += f"Process exited with code {running_command.returncode}"
        if len(running_command.stderr) == 0 and len(running_command.stdout) == 0:
            output += "No output produced"
        if len(running_command.stderr) != 0:
            output += f"STDERR:{running_command.stderr}"
        if len(running_command.stdout) != 0:
            output += f"STDOUT:{running_command.stdout}"
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"
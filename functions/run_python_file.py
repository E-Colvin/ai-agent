import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:

        abs_path_wd = os.path.abspath(working_directory)
        full_target_path = os.path.normpath(os.path.join(abs_path_wd,file_path))

        # Will be True or False
        valid_file_path = os.path.commonpath([abs_path_wd, full_target_path]) == abs_path_wd
        
        #not sure this is how we want to do this, maybe should just return
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(full_target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", full_target_path]
        if args:
            command.extend(args)

        completed_process = subprocess.run(command,capture_output = True,text = True, timeout = 30)

        out_string = ""

        if completed_process.returncode != 0:
            out_string += f"Process exited with code {completed_process.returncode}\n"
        
        if not completed_process.stdout and not completed_process.stderr:
            out_string += f"No output produced\n"
        elif completed_process.stdout:
            out_string += f"STDOUT: {completed_process.stdout}"
        elif completed_process.stderr:
            out_string += f"STDERR: {completed_process.stderr}"
            
        return out_string


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file specified relative to the working directory with arguments args",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file, relative to the working directory",
            ), "args" :types.Schema(
                type = types.Type.ARRAY,
                items = types.Schema(type = types.Type.STRING),
                description="Optional arguments for the python file being run, defaults to None"
            )
        },
        required = ["file_path"]
    ),
)
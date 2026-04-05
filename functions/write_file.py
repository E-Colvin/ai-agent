import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:

        abs_path_wd = os.path.abspath(working_directory)
        full_target_path = os.path.normpath(os.path.join(abs_path_wd,file_path))

        # Will be True or False
        valid_file_path = os.path.commonpath([abs_path_wd, full_target_path]) == abs_path_wd
        
        #not sure this is how we want to do this, maybe should just return
        if not valid_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(full_target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(full_target_path),exist_ok= True)

        with open(full_target_path, "w") as f:
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the content parameter to the file specified by file_path relative to the working directory, this replaces any existing content in the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file, relative to the working directory",
            ),
            "content" : types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the specified file"
            )
        },
        required = ["file_path"]
    ),
)
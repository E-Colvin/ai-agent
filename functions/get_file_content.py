import os
from google.genai import types
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:

        abs_path_wd = os.path.abspath(working_directory)
        full_target_path = os.path.normpath(os.path.join(abs_path_wd,file_path))

        # Will be True or False
        valid_file_path = os.path.commonpath([abs_path_wd, full_target_path]) == abs_path_wd
        
        #not sure this is how we want to do this, maybe should just return
        if not valid_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.exists(full_target_path):
            return (f'Error: "{file_path}" is not a file')
        
        with open(full_target_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except:
        return ("Error: cannot get files contents")

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the first 10000 characters in a file specified relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file, relative to the working directory",
            ),
        },
        required = ["file_path"]
    ),
)
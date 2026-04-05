import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        abs_path_wd = os.path.abspath(working_directory)
        full_target_path = os.path.normpath(os.path.join(abs_path_wd,directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_path_wd, full_target_path]) == abs_path_wd

        #not sure this is how we want to do this, maybe should just return
        if not valid_target_dir:
            return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.exists(full_target_path):
            return (f'Error: "{directory}" is not a directory')

        target_dir_items = os.listdir(full_target_path)
        #print(target_dir_items)
        directory_items = ""
        for item in target_dir_items:
            is_dir = os.path.isdir(os.path.join(full_target_path,item))
            file_size = os.path.getsize(os.path.join(full_target_path,item))

            item_string = f"{item}: file_size={file_size} bytes, is_dir={is_dir}\n"
            directory_items += item_string

        return directory_items


    except:
        return ("Error: cannot get files info")

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
import os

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
        
        os.makedirs(file_path,exist_ok= True)

        with open(full_target_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except:
        return ("Error: failed to write file")
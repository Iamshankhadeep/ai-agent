import os
def get_files_info(working_directory, directory="."):
    absolute_working_dir = os.path.abspath(working_directory)
    current_dir= os.path.abspath(os.path.join(absolute_working_dir,directory))
    if current_dir.startswith(absolute_working_dir):
        if os.path.isdir(current_dir):
            dirs = os.listdir(current_dir)
            for dir in dirs:
                current_path = os.path.join(current_dir,dir)
                print(f'- {dir}: file_size={os.path.getsize(current_path)} bytes, is_dir={os.path.isdir(current_path)}')
            print()
            return
        else:
            print(f'Error: "{directory}" is not a directory\n')
    else: 
        print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory\n')
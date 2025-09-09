import os
def get_file_content(working_directory, file_path):
    absolute_working_dir = os.path.abspath(working_directory)
    current_file= os.path.abspath(os.path.join(absolute_working_dir,file_path))
    if current_file.startswith(absolute_working_dir):
        if os.path.isfile(current_file):
            MAX_CHARS = 10000
            with open(current_file, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                size = os.path.getsize(current_file)
                if size > 10000:
                    file_content_string += f' ...File "{file_path}" truncated at 10000 characters'
                print(file_content_string)
                return file_content_string
        else:
            print(f'Error: File not found or is not a regular file: "{file_path}"')
    else: 
        print(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory\n')
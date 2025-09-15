import os
import sys

def write_file(working_directory, file_path, content):
    working_dir = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_dir,file_path))

    if not file_path_abs.startswith(working_dir):
        print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')

    if not os.path.exists(file_path_abs):
        os.makedirs(os.path.dirname(file_path_abs),exist_ok=True)

    with open(file_path_abs, "w") as w:
        w.write(content)

    print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
import os

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        abs_working_dir = os.path.normpath(os.path.abspath(working_directory))
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))

        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'    Error: "{directory}" is not a directory'

        return "\n".join(map(lambda x: get_file_info(target_dir, x), os.listdir(target_dir)))

    except Exception as e:
        return f"    Error: {e}"


def get_file_info(target_dir: str, name: str) -> str:
    full_name = os.path.join(target_dir, name)
    size = os.path.getsize(full_name)
    dir = os.path.isdir(full_name)

    return f"  - {name}: file_size={size} bytes, is_dir={dir}"

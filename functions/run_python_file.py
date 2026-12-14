import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        cc = subprocess.run(command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30)

        result = ""

        if cc.returncode != 0:
            result += f"Process exited with code {cc.returncode}\n"

        if not cc.stdout and not cc.stderr:
            result += "No output produced\n"

        if cc.stdout:
            result += f"STDOUT: {cc.stdout}\n"

        if cc.stderr:
            result += f"STDERR: {cc.stderr}\n"

        return result

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a python script",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Name of the python script to run",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "List of arguments for run",
                },
            },
            "required": ["file_path"],
        },
    },
}


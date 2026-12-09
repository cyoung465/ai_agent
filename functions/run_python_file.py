import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file_path = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )

        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args is not None:
            for item in args:
                command.extend(item)

        completed_process = subprocess.run(
            command,
            cwd=working_dir_abs,
            check=False,
            capture_output=True,
            text=True,
            timeout=30,
        )

        return_code_str = ""
        if completed_process.returncode != 0:
            return_code_str = f"Process exited with code {completed_process.returncode}"
        stderror_stdout_str = ""
        if len(completed_process.stderr) == 0 and len(completed_process.stdout) == 0:
            stderror_stdout_str = "No output produced"
        else:
            stderror_stdout_str = f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"

        if len(return_code_str) > 0:
            return f"{return_code_str}\n{stderror_stdout_str}"
        else:
            return stderror_stdout_str

    except Exception as error:
        return f"Error: executing Python file: {error}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Using a subprocess, runs the python file provided by the file_path parameter, passing in the (optional) arguments provided in the args parameter. Returns a string containing the STDOUT and STDERR results from running the file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list containing strings of arguments to be passed when running the python file",
                },
                "required": ["file_path"],
            },
        },
    },
}

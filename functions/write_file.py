import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file_path = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )

        if not valid_target_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as error:
        return f"Error: {error}"


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Function to write to a file - takes a path to a file(relative to the working directory) and a string of content as parameters. DOES NOT APPEND - SETS NEW CONTENT/OVERWRITES",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to be written, relative to the working directory",
                },
                "content": {
                    "type": "str",
                    "description": "String of content to be written to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

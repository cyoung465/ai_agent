import os

from config import MAX_CHAR_LIMIT


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file_path = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )

        if not valid_target_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHAR_LIMIT)
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHAR_LIMIT} characters]'
                )
        return file_content_string

    except Exception as error:
        return f"Error: {error}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns the content of a file up to a maximum amount of characters(currently 10_000) provided the file exists within the working directory. Includes a blurb at the end noting if the file had to be truncated.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to retrieve relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}

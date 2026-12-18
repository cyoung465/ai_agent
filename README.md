# AI Agent Harness

A small Python AI coding-agent harness. It sends prompts to an OpenAI-compatible
model through OpenRouter and lets the model use a constrained set of file and
Python tools.

The agent can:

- List files and directories
- Read file contents
- Write or overwrite files
- Execute Python scripts
- Iterate over tool calls while carrying conversation context forward

All file operations and Python processes are confined to the working directory
configured in [`config.py`](config.py). By default, that directory is
`./calculator`.

## Requirements

- Python 3.13 or newer
- [`uv`](https://docs.astral.sh/uv/)
- An OpenRouter API key

## Setup

Install dependencies and create the local environment:

```bash
uv sync
```

Create a `.env` file in the project root:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key
```

## Usage

Run the agent with a natural-language prompt:

```bash
uv run main.py "List the files in the calculator project"
```

Enable verbose output to show token usage and each tool call:

```bash
uv run main.py "Read main.py and explain what it does" --verbose
```

The agent is allowed up to 20 model/tool loops per prompt. Set the limit with
`MAX_AGENT_LOOPS` in [`config.py`](config.py).

## Available Tools

| Tool | Description |
| --- | --- |
| `get_files_info` | Lists entries in a directory with size and file/directory status |
| `get_file_content` | Reads text from a file, up to 10,000 characters |
| `run_python_file` | Runs a `.py` file with optional arguments and captures stdout/stderr |
| `write_file` | Creates or overwrites a file and creates missing parent directories |

Tool implementations live in [`functions/`](functions/), and their OpenAI
tool schemas are exposed by [`call_function.py`](call_function.py).

The harness injects `WORKING_DIRECTORY` into every tool call. Paths supplied to
the model must be relative to that directory, and attempts to read, write, or
execute outside it are rejected.

## Project Structure

```text
.
├── main.py              # Agent loop and command-line interface
├── call_function.py     # Tool registry and tool-call dispatch
├── prompts.py           # System prompt
├── config.py            # Working directory and agent limits
├── functions/           # File-reading, writing, and Python execution tools
├── calculator/          # Default sandboxed working directory
└── test_*.py            # Tool behavior checks
```

## Running the Check Scripts

The repository includes standalone checks for each tool:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
```

These scripts exercise allowed paths as well as directory and outside-sandbox
edge cases.

## Security

This is a local harness designed for experimentation. Python execution is
performed with `subprocess`, so a permitted script can perform actions available
to the user running the process. Keep `WORKING_DIRECTORY` narrowly scoped and
review prompts and generated scripts before use in a trusted environment.

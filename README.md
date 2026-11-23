# Subako function template (Python)

A Subako function package written with [`subako-function-sdk`](https://github.com/subako-ai/subako-function-sdk-python). Each tool becomes a function an agent can call.

1. Rename `my-function` in `pyproject.toml` and `subako-package.json` (lowercase letters, digits and `-`, up to 32 characters), and describe the package there.
2. Write tools in `main.py` and list them in `serve()`. A tool's name is its function's name, its docstring is the description the model reads, and its type hints are the schema of its arguments.
3. Check and build:

   ```sh
   uv sync
   uv run pyright
   uv run subako-function-sdk build            # writes dist/
   uv run subako-function-sdk pack             # packs dist/ into my-function.tar.gz
   subako function create my-function.tar.gz   # or: subako function push <function-id> my-function.tar.gz
   ```

Tools run on CPython 3.15 compiled to WebAssembly. Dependencies you add with `uv add` ship with the package and must be pure Python; the build refuses compiled ones (numpy, pydantic). `subako_function_sdk.http` goes through Subako, which applies the function's network access and credentials; `requests`, `httpx` and `urllib.request` do not work.

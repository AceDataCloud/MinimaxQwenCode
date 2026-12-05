# MiniMax H3

<img src="assets/icon.png" width="72" alt="MiniMax H3">

[简体中文](readme/README_zh_Hans.md)

Create MiniMax H3 videos using supported text and media inputs through Ace Data Cloud, and retrieve the original task. Maintained by Ace Data Cloud for its API customers. The extension requires Qwen Code, Python 3.10 or later, and [uv](https://docs.astral.sh/uv/).

## Install

```sh
qwen extensions install https://github.com/AceDataCloud/MinimaxQwenCode
```

Open [Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen) to obtain a key with access to this service. Set it as `ACEDATACLOUD_MINIMAX_TOKEN` in the environment that starts Qwen Code; the extension supplies it to the MCP subprocess. Keep the key out of prompts and project files.

## First use

Run `/minimax-h3-guide` to read the installed package's local model reference. This does not verify the key, service access, balance, or current pricing. Check [current pricing](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen) and the [service guide](https://platform.acedata.cloud/documents/minimax-mcp?utm_source=github&utm_medium=referral&utm_campaign=evergreen) before requesting an API operation. Operations may consume credits.

For an asynchronous request, keep its returned task ID and use `minimax_get_task` to check that same task. A pending task is not a reason to submit a new generation. Show a result only after the task succeeds and its output is available.

`minimax_delete_task` deletes a task. Confirm the exact task ID and get the user’s explicit approval before calling it.

## Tools

`minimax_list_models`, `minimax_list_actions`, `minimax_list_tasks`, `minimax_get_task`, `minimax_get_tasks_batch`, `minimax_delete_task`, `minimax_generate_video_from_text`, `minimax_generate_video_from_images`, `minimax_generate_video_from_audio`, `minimax_generate_video`.

The extension runs [mcp-minimax 2026.11.30.3](https://pypi.org/project/mcp-minimax/2026.11.30.3/) over stdio.

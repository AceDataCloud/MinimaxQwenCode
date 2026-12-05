# MiniMax H3

Use `minimax_list_models` for the local model reference. It does not verify credentials, access, balance, or current prices. Check the [service guide](https://platform.acedata.cloud/documents/minimax-mcp?utm_source=qwen-code&utm_medium=referral&utm_campaign=evergreen) and [pricing](https://platform.acedata.cloud/models?utm_source=qwen-code&utm_medium=referral&utm_campaign=evergreen) before an API operation. For setup, use [Applications](https://platform.acedata.cloud/console/applications?utm_source=qwen-code&utm_medium=referral&utm_campaign=evergreen); keep the key out of chat and project files.

For an explicitly requested generation, inspect the tool schema, submit once, preserve the original task ID, and use `minimax_get_task` to check it. Do not retry a paid submission just because the task is pending. Present output only after terminal success and an available result.

Before `minimax_delete_task`, confirm the exact task ID and obtain the user’s explicit approval. Never delete automatically.

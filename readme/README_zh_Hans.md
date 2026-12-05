# MiniMax H3

<img src="../assets/icon.png" width="72" alt="MiniMax H3">

[English](../README.md)

通过 Ace Data Cloud 使用文字及支持的媒体输入创建 MiniMax H3 视频，并查询原任务。扩展由 Ace Data Cloud 维护，需要 Qwen Code、Python 3.10 或更高版本及 [uv](https://docs.astral.sh/uv/)。

```sh
qwen extensions install https://github.com/AceDataCloud/MinimaxQwenCode
```

在[应用管理](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)获取具有该服务权限的密钥，并在启动 Qwen Code 的环境设置 `ACEDATACLOUD_MINIMAX_TOKEN`。密钥会传给该 MCP 子进程；不要写进聊天或项目文件。

先用 `/minimax-h3-guide` 查看包内模型参考；这不能验证密钥、权限、余额或当前价格。调用 API 前查看[当前价格](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)和[服务指南](https://platform.acedata.cloud/documents/minimax-mcp?utm_source=github&utm_medium=referral&utm_campaign=evergreen)，实际操作可能消耗额度。

异步请求提交后保存返回的任务 ID，用 `minimax_get_task` 查询同一个任务；等待期间不要重新生成。确认任务成功且输出可用后再展示结果。

`minimax_delete_task` 会删除任务；调用前须确认准确任务 ID 并获得用户明确同意。

可用工具：`minimax_list_models`, `minimax_list_actions`, `minimax_list_tasks`, `minimax_get_task`, `minimax_get_tasks_batch`, `minimax_delete_task`, `minimax_generate_video_from_text`, `minimax_generate_video_from_images`, `minimax_generate_video_from_audio`, `minimax_generate_video`。扩展固定使用 [mcp-minimax 2026.11.30.3](https://pypi.org/project/mcp-minimax/2026.11.30.3/)。

# Local CLI Agent Starter

这是一个可直接运行的本地命令行 Agent 骨架，适合你在 Mac 上先快速开始自动化。

## 功能

- 交互式对话输入
- 内置 `/help`、`/plan`、`/run`、`/stata` 指令
- 支持把自然语言目标转成 `Stata` 批处理命令模板
- 默认 `dry-run`，避免误执行

## 运行

```bash
python3 agent.py
```

## 常用命令

- `/help`：查看帮助
- `/plan 目标`：生成执行计划
- `/stata /path/to/file.do`：生成 Stata CLI 命令
- `/run <shell command>`：执行 shell 命令（默认 dry-run）
- `/quit`：退出

## 例子

```text
> /plan 每天早上自动跑 do 文件并保存日志
> /stata ~/work/analysis.do
> /run ls -la
```

如果你要真正执行 `/run`，可设置环境变量：

```bash
AGENT_DRY_RUN=0 python3 agent.py
```

#!/usr/bin/env python3
from __future__ import annotations

import os
import shlex
import subprocess
from dataclasses import dataclass


@dataclass
class AgentConfig:
    dry_run: bool = os.getenv("AGENT_DRY_RUN", "1") != "0"


HELP = """可用命令：
  /help                  显示帮助
  /plan <目标>            生成简单执行计划
  /stata <do文件路径>      生成 macOS 下 Stata 批处理命令
  /run <shell命令>        执行 shell（默认 dry-run）
  /quit                  退出
"""


def plan_for_goal(goal: str) -> str:
    steps = [
        "1) 明确输入/输出（数据、脚本、日志路径）",
        "2) 先做最小可运行验证（单次执行）",
        "3) 固化成脚本（参数化路径）",
        "4) 加入日志与错误检查",
        "5) 再接入定时任务（cron/launchd）",
    ]
    return "目标：" + goal + "\n" + "\n".join(steps)


def stata_command(do_file: str) -> str:
    do_file = os.path.expanduser(do_file)
    candidates = [
        "/Applications/Stata/StataMP.app/Contents/MacOS/stata-mp",
        "/Applications/Stata/StataSE.app/Contents/MacOS/stata-se",
        "/Applications/Stata/Stata.app/Contents/MacOS/stata",
    ]
    binary = "<请替换为你的 Stata 可执行文件路径>"
    for c in candidates:
        if os.path.exists(c):
            binary = c
            break
    return f'{shlex.quote(binary)} -b do {shlex.quote(do_file)}'


def run_shell(command: str, cfg: AgentConfig) -> str:
    if cfg.dry_run:
        return f"[dry-run] 未执行：{command}"

    proc = subprocess.run(
        command,
        shell=True,
        check=False,
        capture_output=True,
        text=True,
    )
    out = proc.stdout.strip()
    err = proc.stderr.strip()
    parts = [f"exit_code={proc.returncode}"]
    if out:
        parts.append("stdout:\n" + out)
    if err:
        parts.append("stderr:\n" + err)
    return "\n\n".join(parts)


def main() -> None:
    cfg = AgentConfig()
    print("Local Agent 已启动。输入 /help 查看命令。")
    while True:
        try:
            raw = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n再见。")
            return

        if not raw:
            continue
        if raw == "/quit":
            print("再见。")
            return
        if raw == "/help":
            print(HELP)
            continue
        if raw.startswith("/plan "):
            print(plan_for_goal(raw[6:].strip()))
            continue
        if raw.startswith("/stata "):
            print(stata_command(raw[7:].strip()))
            continue
        if raw.startswith("/run "):
            print(run_shell(raw[5:].strip(), cfg))
            continue

        print("我还不认识这个指令。先试试 /help。")


if __name__ == "__main__":
    main()

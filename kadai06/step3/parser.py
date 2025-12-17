"""
parser.py
Step3: Hackアセンブラ用 Parser クラス（A命令/C命令だけ対応、ラベルはまだ扱わない）

役割:
    - .asm ファイルを1行ずつ読み込む
    - コメントや空行をスキップする
    - 現在の命令の種類 (A or C) を判定する
    - C命令の dest / comp / jump を取り出す
"""

from __future__ import annotations
from pathlib import Path
from typing import Optional, TextIO

class Parser:
    def __init__(self, input_path: Path):
        self.file: TextIO = input_path.open(encoding="utf-8")
        self.current_command: Optional[str] = None
        self._next_line: Optional[str] = None

    def _read_next_command_line(self) -> Optional[str]:
        """
        コメント/空行をスキップして、次の命令行を返す。
        もうなければ None。
        """
        while True:
            line = self.file.readline()
            if line == "":   # EOF
                return None

            stripped = line.strip()

            # 空行 or コメント行
            if stripped == "" or stripped.startswith("//"):
                continue

            # 行末コメントを削る
            comment_pos = stripped.find("//")
            if comment_pos != -1:
                stripped = stripped[:comment_pos].strip()

            if stripped == "":
                continue

            return stripped

    def has_more_commands(self) -> bool:
        if self._next_line is None:
            self._next_line = self._read_next_command_line()
        return self._next_line is not None

    def advance(self) -> None:
        if self._next_line is None:
            self._next_line = self._read_next_command_line()
        self.current_command = self._next_line
        self._next_line = None

    def command_type(self) -> str:
        cmd = self.current_command
        assert cmd is not None
        if cmd.startswith("@"):
            return "A"
        else:
            # Step3ではラベルは出てこない前提
            return "C"

    def symbol(self) -> str:
        cmd = self.current_command
        assert cmd is not None and cmd.startswith("@")
        return cmd[1:]

    def dest(self) -> str:
        cmd = self.current_command
        assert cmd is not None
        if "=" in cmd:
            left, _ = cmd.split("=", 1)
            return left
        else:
            return ""

    def comp(self) -> str:
        cmd = self.current_command
        assert cmd is not None
        if "=" in cmd:
            _, right = cmd.split("=", 1)
        else:
            right = cmd

        if ";" in right:
            comp_part, _ = right.split(";", 1)
        else:
            comp_part = right

        return comp_part

    def jump(self) -> str:
        cmd = self.current_command
        assert cmd is not None
        if ";" in cmd:
            _, j = cmd.split(";", 1)
            return j
        else:
            return ""


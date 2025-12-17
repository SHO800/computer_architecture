"""
parser_step4_skeleton.py
Step4: ラベル (XXX) を扱える Parser

命令の種類:
    - A命令: @xxx
    - C命令: dest=comp;jump
    - L命令: (XXX)    ← ラベル定義
"""

from __future__ import annotations
from pathlib import Path
from typing import Optional, TextIO

class Parser:
    def __init__(self, input_path: Path):
        # TODO: Step3 とほぼ同じ
        # self.file: TextIO = input_path.open(encoding="utf-8")
        # self.current_command: Optional[str] = None
        # self._next_line: Optional[str] = None
        pass

    def _read_next_command_line(self) -> Optional[str]:
        """
        コメント/空行をスキップして、次の「命令行」を返す。
        もうなければ None。
        """
        # while True:
        #     line = self.file.readline()
        #     if line == "":
        #         return None
        #     stripped = line.strip()
        #     if stripped == "" or stripped.startswith("//"):
        #         continue
        #     # 行末コメント削除
        #     comment_pos = stripped.find("//")
        #     if comment_pos != -1:
        #         stripped = stripped[:comment_pos].strip()
        #     if stripped == "":
        #         continue
        #     return stripped
        pass

    def has_more_commands(self) -> bool:
        # if self._next_line is None:
        #     self._next_line = self._read_next_command_line()
        # return self._next_line is not None
        pass

    def advance(self) -> None:
        # if self._next_line is None:
        #     self._next_line = self._read_next_command_line()
        # self.current_command = self._next_line
        # self._next_line = None
        pass

    def command_type(self) -> str:
        """
        現在の命令の種類を返す:
            "A" : A命令
            "C" : C命令
            "L" : ラベル定義 (XXX)
        """
        # cmd = self.current_command
        # assert cmd is not None
        # if cmd.startswith("@"):
        #     return "A"
        # elif cmd.startswith("(") and cmd.endswith(")"):
        #     return "L"
        # else:
        #     return "C"
        pass

    def symbol(self) -> str:
        """
        A命令 or L命令 のシンボル部分を返す
            @21   -> "21"
            (LOOP)-> "LOOP"
        """
        # cmd = self.current_command
        # assert cmd is not None
        # if cmd.startswith("@"):
        #     return cmd[    :    ]
        # elif cmd.startswith("(") and cmd.endswith(")"):
        #     return cmd[    :    ]
        # else:
        #     raise ValueError("symbol() called but not A/L command: " + cmd)
        pass

    # C命令用は Step3 と同じ

    def dest(self) -> str:
        # cmd = self.current_command
        # assert cmd is not None
        # if "=" in cmd:
        #     left, _ = cmd.split("=", 1)
        #     return left
        # else:
        #     return ""
        pass

    def comp(self) -> str:
        # cmd = self.current_command
        # assert cmd is not None
        # if "=" in cmd:
        #     _, right = cmd.split("=", 1)
        # else:
        #     right = cmd
        # if ";" in right:
        #     comp_part, _ = right.split(";", 1)
        # else:
        #     comp_part = right
        # return comp_part
        pass

    def jump(self) -> str:
        # cmd = self.current_command
        # assert cmd is not None
        # if ";" in cmd:
        #     _, j = cmd.split(";", 1)
        #     return j
        # else:
        #     return ""
        pass


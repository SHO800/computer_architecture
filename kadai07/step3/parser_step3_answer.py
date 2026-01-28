"""
Step3: push/pop対応のParser（local, argument, this, thatのみ）
"""

from pathlib import Path

class Parser:
    def __init__(self, input_path: Path):
        raw_lines = input_path.read_text(encoding="utf-8").splitlines()

        self.lines = []
        for line in raw_lines:
            cleaned = self._clean_line(line)
            if cleaned:
                self.lines.append(cleaned)

        self.current_command = None
        self.current_index = -1

    def _clean_line(self, line: str) -> str:
        if "//" in line:
            line = line.split("//", 1)[0]
        return line.strip()

    def has_more_commands(self) -> bool:
        return self.current_index + 1 < len(self.lines)

    def advance(self) -> None:
        self.current_index += 1
        self.current_command = self.lines[self.current_index]

    def command_type(self) -> str:
        if self.current_command is None:
            raise ValueError("advance() が呼ばれていません")

        parts = self.current_command.split()
        cmd = parts[0]

        if cmd == "push":
            return "C_PUSH"
        elif cmd == "pop":
            return "C_POP"
        else:
            raise NotImplementedError(f"Step3 ではこのコマンドは扱いません: {cmd}")

    def arg1(self) -> str:
        parts = self.current_command.split()
        return parts[1]  # セグメント名

    def arg2(self) -> int:
        parts = self.current_command.split()
        return int(parts[2])  # インデックス

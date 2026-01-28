"""
Step9: 関数リターン対応のParser（step8までの機能を含む）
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
        elif cmd in ("add", "sub", "neg", "eq", "gt", "lt", "and", "or", "not"):
            return "C_ARITHMETIC"
        elif cmd == "label":
            return "C_LABEL"
        elif cmd == "goto":
            return "C_GOTO"
        elif cmd == "if-goto":
            return "C_IF"
        elif cmd == "function":
            return "C_FUNCTION"
        elif cmd == "call":
            return "C_CALL"
        elif cmd == "return":
            return "C_RETURN"
        else:
            raise NotImplementedError(f"Step9 ではこのコマンドは扱いません: {cmd}")

    def arg1(self) -> str:
        parts = self.current_command.split()
        cmd = parts[0]
        
        if self.command_type() == "C_ARITHMETIC":
            return cmd  # 算術コマンド名を返す
        
        if self.command_type() == "C_RETURN":
            raise ValueError("arg1() should not be called for return")
        
        return parts[1]  # セグメント名、ラベル名、関数名

    def arg2(self) -> int:
        parts = self.current_command.split()
        ctype = self.command_type()
        
        if ctype not in ("C_PUSH", "C_POP", "C_FUNCTION", "C_CALL"):
            raise ValueError(f"arg2() should not be called for {ctype}")
        
        return int(parts[2])

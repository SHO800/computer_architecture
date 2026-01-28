"""
Step5: 算術・メモリアクセスの統合テスト
"""

import sys
from pathlib import Path

from parser_step5_answer import Parser

class CodeWriter:
    def __init__(self, output_path: Path, file_name: str):
        self.out = output_path.open("w", encoding="utf-8")
        self.file_name = file_name
        self.cmp_counter = 0

    def _w(self, line: str):
        """1行書き出すヘルパ"""
        self.out.write(...)  # TODO: line + "\n"

    def push_d(self):
        """Dレジスタの内容をスタックにpush"""
        self._w("@SP")
        self._w(...)  # "A=M"
        self._w(...)  # "M=D"
        self._w("@SP")
        self._w(...)  # "M=M+1"

    def pop_to_d(self):
        """スタックからpopしてDに格納"""
        self._w("@SP")
        self._w(...)  # "AM=M-1"
        self._w(...)  # "D=M"

    def write_push_constant(self, value: int):
        """Step1で実装済み"""
        self._w(f"@{value}")
        self._w(...)  # "D=A"
        self.push_d()

    def write_arithmetic(self, command: str):
        """Step2で実装済み"""
        # 2項演算
        if command in ("add", "sub", "and", "or"):
            self.pop_to_d()
            self._w("@R13")
            self._w(...)  # "M=D"
            self.pop_to_d()

            if command == "add":
                self._w("@R13")
                self._w(...)  # "D=D+M"
            elif command == "sub":
                self._w("@R13")
                self._w(...)  # "D=D-M"
            elif command == "and":
                self._w("@R13")
                self._w(...)  # "D=D&M"
            elif command == "or":
                self._w("@R13")
                self._w(...)  # "D=D|M"

            self.push_d()
            return

        # 単項演算
        if command in ("neg", "not"):
            self.pop_to_d()
            if command == "neg":
                self._w(...)  # "D=-D"
            elif command == "not":
                self._w(...)  # "D=!D"
            self.push_d()
            return

        # 比較演算
        if command in ("eq", "gt", "lt"):
            self.pop_to_d()
            self._w("@R13")
            self._w("M=D")
            self.pop_to_d()
            self._w("@R13")
            self._w(...)  # "D=D-M"

            label_true = f"{command.upper()}_TRUE_{self.cmp_counter}"
            label_end = f"{command.upper()}_END_{self.cmp_counter}"
            self.cmp_counter = ...  # += 1

            if command == "eq":
                jmp = ...
            elif command == "gt":
                jmp = ...
            else:
                jmp = ...

            self._w(f"@{label_true}")
            self._w(f"D;{jmp}")

            self._w("@SP")
            self._w("A=M")
            self._w(...)  # "M=0"
            self._w("@SP")
            self._w("M=M+1")
            self._w(f"@{label_end}")
            self._w(...)  # "0;JMP"

            self._w(f"({label_true})")
            self._w("@SP")
            self._w("A=M")
            self._w(...)  # "M=-1"
            self._w("@SP")
            self._w("M=M+1")

            self._w(f"({label_end})")
            return

        raise ValueError(f"Unknown arithmetic command: {command}")

    def write_push(self, segment: str, index: int):
        """Step3, Step4で実装済み"""
        if segment == "constant":
            self.write_push_constant(index)
            return

        if segment in ("local", "argument", "this", "that"):
            base = {
                "local": ...,  # TODO: "LCL"
                "argument": ...,  # TODO: "ARG"
                "this": ...,  # TODO: "THIS"
                "that": ...,  # TODO: "THAT"
            }[segment]

            self._w(f"@{index}")
            self._w(...)  # "D=A"
            self._w(f"@{base}")
            self._w(...)  # "A=M+D"
            self._w(...)  # "D=M"
            self.push_d()
            return

        if segment == "temp":
            addr = ...  # 5 + index
            self._w(f"@{addr}")
            self._w(...)  # "D=M"
            self.push_d()
            return

        if segment == "pointer":
            reg = ...  # "THIS" if index == 0 else "THAT"
            self._w(f"@{reg}")
            self._w(...)  # "D=M"
            self.push_d()
            return

        if segment == "static":
            label = ...  # f"{self.file_name}.{index}"
            self._w(f"@{label}")
            self._w(...)  # "D=M"
            self.push_d()
            return

        raise ValueError(f"Unknown segment: {segment}")

    def write_pop(self, segment: str, index: int):
        """Step3, Step4で実装済み"""
        if segment in ("local", "argument", "this", "that"):
            base = {
                "local": ...,  # TODO: "LCL"
                "argument": ...,  # TODO: "ARG"
                "this": ...,  # TODO: "THIS"
                "that": ...,  # TODO: "THAT"
            }[segment]

            self._w(f"@{index}")
            self._w(...)  # "D=A"
            self._w(f"@{base}")
            self._w(...)  # "D=M+D"
            self._w("@R13")
            self._w(...)  # "M=D"

            self.pop_to_d()

            self._w("@R13")
            self._w(...)  # "A=M"
            self._w(...)  # "M=D"
            return

        if segment == "temp":
            addr = ...  # 5 + index
            self.pop_to_d()
            self._w(f"@{addr}")
            self._w(...)  # "M=D"
            return

        if segment == "pointer":
            reg = ...  # "THIS" if index == 0 else "THAT"
            self.pop_to_d()
            self._w(f"@{reg}")
            self._w(...)  # "M=D"
            return

        if segment == "static":
            label = ...  # f"{self.file_name}.{index}"
            self.pop_to_d()
            self._w(f"@{label}")
            self._w(...)  # "M=D"
            return

        raise ValueError(f"Unknown segment: {segment}")

    def close(self):
        if self.out and not self.out.closed:
            self.out.close()

def main():
    if len(sys.argv) != 2:
        print("Usage: python vm_step5_skeleton.py Prog.vm")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = input_path.with_suffix(".asm")
    file_name = input_path.stem

    parser = Parser(input_path)
    writer = CodeWriter(output_path, file_name)

    while parser.has_more_commands():
        parser.advance()
        ctype = parser.command_type()

        if ctype == "C_PUSH":
            segment = parser.arg1()
            index = parser.arg2()
            writer.write_push(segment, index)

        elif ctype == "C_POP":
            segment = parser.arg1()
            index = parser.arg2()
            writer.write_pop(segment, index)

        elif ctype == "C_ARITHMETIC":
            command = parser.arg1()
            writer.write_arithmetic(command)

        else:
            raise NotImplementedError(f"Step5 未対応: {ctype}")

    writer.close()
    print(f"出力しました: {output_path}")

if __name__ == "__main__":
    main()

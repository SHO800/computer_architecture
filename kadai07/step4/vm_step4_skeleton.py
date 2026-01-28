"""
Step4: メモリセグメント（temp, pointer, static）のpush/pop実装
"""

import sys
from pathlib import Path

# Step4のParserを使用
from parser_step4_answer import Parser

class CodeWriter:
    def __init__(self, output_path: Path, file_name: str):
        self.out = output_path.open("w", encoding="utf-8")
        self.file_name = file_name  # static 用

    def _w(self, line: str):
        """1行書き出すヘルパ"""
        self.out.write(line + "\n")

    def push_d(self):
        """Dレジスタの内容をスタックにpush"""
        self._w("@SP")
        self._w("A=M")
        self._w("M=D")
        self._w("@SP")
        self._w("M=M+1")

    def pop_to_d(self):
        """スタックからpopしてDに格納"""
        self._w("@SP")
        self._w("AM=M-1")
        self._w("D=M")

    def write_push(self, segment: str, index: int):
        if segment == "constant":
            # Step1 で実装済み
            self._w(f"@{index}")
            self._w("D=A")
            self.push_d()
            return

        elif segment in ("local", "argument", "this", "that"):
            # Step3 で実装済み
            base = {
                "local": "LCL",
                "argument": "ARG",
                "this": "THIS",
                "that": "THAT"
            }[segment]

            self._w(f"@{index}")
            self._w("D=A")
            self._w(f"@{base}")
            self._w("A=M+D")
            self._w("D=M")
            self.push_d()
            return

        elif segment == "temp":
            # 基底アドレスは 5
            # TODO: RAM[5 + index] を push
            addr = 5 + index
            self._w(f"@{addr}")
            self._w("D=M")
            self.push_d()
            return

        elif segment == "pointer":
            # pointer 0 → THIS
            # pointer 1 → THAT
            # TODO: 対応するレジスタの値を push
            reg = "THIS" if index == 0 else "THAT"
            self._w(f"@{reg}")
            self._w("D=M")
            self.push_d()
            return

        elif segment == "static":
            # static は "FileName.index" というラベルで表す
            # 例: Foo.vm → Foo.3
            # TODO: そのラベルを参照して push
            label = f"{self.file_name}.{index}"
            self._w(f"@{label}")
            self._w("D=M")
            self.push_d()
            return

        else:
            raise ValueError(f"Unknown segment: {segment}")

    def write_pop(self, segment: str, index: int):
        if segment in ("local", "argument", "this", "that"):
            # Step3 で実装済み
            base = {
                "local": "LCL",
                "argument": "ARG",
                "this": "THIS",
                "that": "THAT"
            }[segment]

            self._w(f"@{index}")
            self._w("D=A")
            self._w(f"@{base}")
            self._w("D=M+D")
            self._w("@R13")
            self._w("M=D")

            self.pop_to_d()

            self._w("@R13")
            self._w("A=M")
            self._w("M=D")
            return

        elif segment == "temp":
            # TODO: RAM[5 + index] に pop
            addr = 5 + index
            self.pop_to_d()
            self._w(f"@{addr}")
            self._w("M=D")
            return

        elif segment == "pointer":
            # pointer 0 → THIS
            # pointer 1 → THAT
            # TODO: レジスタに直接 pop
            reg = "THIS" if index == 0 else "THAT"
            self.pop_to_d()
            self._w(f"@{reg}")
            self._w("M=D")
            return

        elif segment == "static":
            # TODO: Foo.3 のような変数に pop
            label = f"{self.file_name}.{index}"
            self.pop_to_d()
            self._w(f"@{label}")
            self._w("M=D")
            return

        else:
            raise ValueError(f"Unknown segment: {segment}")

    def close(self):
        if self.out and not self.out.closed:
            self.out.close()

def main():
    if len(sys.argv) != 2:
        print("Usage: python vm_step4_skeleton.py Prog.vm")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = input_path.with_suffix(".asm")
    file_name = input_path.stem  # 拡張子を除いたファイル名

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

        else:
            raise NotImplementedError(f"Step4 未対応: {ctype}")

    writer.close()
    print(f"出力しました: {output_path}")

if __name__ == "__main__":
    main()

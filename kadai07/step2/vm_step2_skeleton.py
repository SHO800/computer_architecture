"""
Step2: 算術・論理コマンドの実装
add, sub, neg, eq, gt, lt, and, or, not
"""

import sys
from pathlib import Path

# Step2のParserを使用
from parser_step2_answer import Parser

class CodeWriter:
    def __init__(self, output_path: Path):
        self.out = output_path.open("w", encoding="utf-8")
        self.cmp_counter = 0  # 比較演算のラベル用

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

    def write_push_constant(self, value: int):
        """Step1で実装済み"""
        self._w(f"@{value}")
        self._w("D=A")
        self.push_d()

    def write_arithmetic(self, command: str):
        """
        算術・論理コマンドを ASM に変換して書き出す。
        command: "add", "sub", "neg", "eq", "gt", "lt", ...
        """

        if command in ("add", "sub", "and", "or"):
            # 2項演算
            # TODO: y = pop(), x = pop(), x op y → push
            self.pop_to_d()      # D = y
            self._w("@R13")
            self._w("M=D")       # R13 = y
            self.pop_to_d()      # D = x

            if command == "add":
                self._w("@R13")
                self._w("D=D+M")     # D = x + y
            elif command == "sub":
                self._w("@R13")
                self._w("D=D-M")     # D = x - y
            elif command == "and":
                self._w("@R13")
                self._w("D=D&M")
            elif command == "or":
                self._w("@R13")
                self._w("D=D|M")

            self.push_d()
            return

        elif command in ("neg", "not"):
            # 単項演算
            # TODO: y = pop(), op y → push
            self.pop_to_d()
            if command == "neg":
                self._w("D=-D")
            elif command == "not":
                self._w("D=!D")
            self.push_d()
            return

        elif command in ("eq", "gt", "lt"):
            # 比較演算
            # TODO: x - y を計算して D に入れる
            #   ジャンプ命令で true/false を判定
            #   ラベルが衝突しないように self.cmp_counter を使う
            self.pop_to_d()      # D = y
            self._w("@R13")
            self._w("M=D")       # R13 = y
            self.pop_to_d()      # D = x
            self._w("@R13")
            self._w("D=D-M")     # D = x - y

            # ラベル生成
            label_true = f"{command.upper()}_TRUE_{self.cmp_counter}"
            label_end = f"{command.upper()}_END_{self.cmp_counter}"
            self.cmp_counter += 1

            # 条件ジャンプ
            if command == "eq":
                jmp = "JEQ"
            elif command == "gt":
                jmp = "JGT"
            else:  # lt
                jmp = "JLT"

            self._w(f"@{label_true}")
            self._w(f"D;{jmp}")

            # false の場合: 0 を push
            self._w("@SP")
            self._w("A=M")
            self._w("M=0")
            self._w("@SP")
            self._w("M=M+1")
            self._w(f"@{label_end}")
            self._w("0;JMP")

            # true の場合: -1 を push
            self._w(f"({label_true})")
            self._w("@SP")
            self._w("A=M")
            self._w("M=-1")
            self._w("@SP")
            self._w("M=M+1")

            # 終了ラベル
            self._w(f"({label_end})")
            return

        else:
            raise ValueError(f"Unknown arithmetic command: {command}")

    def close(self):
        if self.out and not self.out.closed:
            self.out.close()

def main():
    if len(sys.argv) != 2:
        print("Usage: python vm_step2_skeleton.py Prog.vm")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = input_path.with_suffix(".asm")

    parser = Parser(input_path)
    writer = CodeWriter(output_path)

    while parser.has_more_commands():
        parser.advance()
        ctype = parser.command_type()

        if ctype == "C_PUSH":
            segment = parser.arg1()
            index = parser.arg2()
            if segment == "constant":
                writer.write_push_constant(index)
            else:
                raise NotImplementedError(f"Step2 では push constant のみ対応: {segment}")

        elif ctype == "C_ARITHMETIC":
            command = parser.arg1()
            writer.write_arithmetic(command)

        else:
            raise NotImplementedError(f"Step2 未対応: {ctype}")

    writer.close()
    print(f"出力しました: {output_path}")

if __name__ == "__main__":
    main()

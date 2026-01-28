"""
Step6: プログラム制御フロー（label, goto, if-goto）の実装
step5の機能を含む
"""

import sys
from pathlib import Path

from parser_step6_answer import Parser

class CodeWriter:
    def __init__(self, output_path: Path, file_name: str):
        self.out = output_path.open("w", encoding="utf-8")
        self.file_name = file_name
        self.cmp_counter = 0

    def _w(self, line: str):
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
        """constantセグメントのpush"""
        self._w(f"@{value}")
        self._w("D=A")
        self.push_d()

    def write_arithmetic(self, command: str):
        """算術コマンドの実装"""
        if command in ("add", "sub", "and", "or"):
            self.pop_to_d()
            self._w("@R13")
            self._w("M=D")
            self.pop_to_d()

            if command == "add":
                self._w("@R13")
                self._w("D=D+M")
            elif command == "sub":
                self._w("@R13")
                self._w("D=D-M")
            elif command == "and":
                self._w("@R13")
                self._w("D=D&M")
            elif command == "or":
                self._w("@R13")
                self._w("D=D|M")

            self.push_d()
            return

        if command in ("neg", "not"):
            self.pop_to_d()
            if command == "neg":
                self._w("D=-D")
            elif command == "not":
                self._w("D=!D")
            self.push_d()
            return

        if command in ("eq", "gt", "lt"):
            self.pop_to_d()
            self._w("@R13")
            self._w("M=D")
            self.pop_to_d()
            self._w("@R13")
            self._w("D=D-M")

            label_true = f"{command.upper()}_TRUE_{self.cmp_counter}"
            label_end = f"{command.upper()}_END_{self.cmp_counter}"
            self.cmp_counter += 1

            if command == "eq":
                jmp = "JEQ"
            elif command == "gt":
                jmp = "JGT"
            else:
                jmp = "JLT"

            self._w(f"@{label_true}")
            self._w(f"D;{jmp}")

            self._w("@SP")
            self._w("A=M")
            self._w("M=0")
            self._w("@SP")
            self._w("M=M+1")
            self._w(f"@{label_end}")
            self._w("0;JMP")

            self._w(f"({label_true})")
            self._w("@SP")
            self._w("A=M")
            self._w("M=-1")
            self._w("@SP")
            self._w("M=M+1")

            self._w(f"({label_end})")
            return

        raise ValueError(f"Unknown arithmetic command: {command}")

    def write_push(self, segment: str, index: int):
        """pushコマンドの実装"""
        if segment == "constant":
            self.write_push_constant(index)
            return

        if segment in ("local", "argument", "this", "that"):
            base = {
                "local": "LCL",
                "argument": "ARG",
                "this": "THIS",
                "that": "THAT",
            }[segment]

            self._w(f"@{index}")
            self._w("D=A")
            self._w(f"@{base}")
            self._w("A=M+D")
            self._w("D=M")
            self.push_d()
            return

        if segment == "temp":
            addr = 5 + index
            self._w(f"@{addr}")
            self._w("D=M")
            self.push_d()
            return

        if segment == "pointer":
            reg = "THIS" if index == 0 else "THAT"
            self._w(f"@{reg}")
            self._w("D=M")
            self.push_d()
            return

        if segment == "static":
            label = f"{self.file_name}.{index}"
            self._w(f"@{label}")
            self._w("D=M")
            self.push_d()
            return

        raise ValueError(f"Unknown segment: {segment}")

    def write_pop(self, segment: str, index: int):
        """popコマンドの実装"""
        if segment in ("local", "argument", "this", "that"):
            base = {
                "local": "LCL",
                "argument": "ARG",
                "this": "THIS",
                "that": "THAT",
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

        if segment == "temp":
            addr = 5 + index
            self.pop_to_d()
            self._w(f"@{addr}")
            self._w("M=D")
            return

        if segment == "pointer":
            reg = "THIS" if index == 0 else "THAT"
            self.pop_to_d()
            self._w(f"@{reg}")
            self._w("M=D")
            return

        if segment == "static":
            label = f"{self.file_name}.{index}"
            self.pop_to_d()
            self._w(f"@{label}")
            self._w("M=D")
            return

        raise ValueError(f"Unknown segment: {segment}")

    def write_label(self, label: str):
        """label コマンド: ラベルを定義"""
        # TODO: ラベル名にファイル名をプレフィックスとして付ける
        # 例: "LOOP" → "FileName$LOOP"
        # ヒント: self.file_name を使用
        self._w(f"({self.file_name}${label})")
        return 
    

    def write_goto(self, label: str):
        """goto コマンド: 無条件ジャンプ"""
        # TODO: @ラベル, 0;JMP
        # ヒント: write_labelと同じようにファイル名をプレフィックスとして付ける
        self._w(f"@{self.file_name}${label}")
        self._w("0;JMP")
        return
            
    
    

    def write_if(self, label: str):
        """if-goto コマンド: 条件付きジャンプ"""
        # TODO:
        # 1. スタックから値をpop（pop_to_d()を使用）
        # 2. 0でなければジャンプ（D;JNE）
        # ヒント: write_gotoと同じようにファイル名をプレフィックスとして付ける
        self.pop_to_d()
        self._w( f"@{self.file_name}${label}")
        self._w("D;JNE")
        return


    def close(self):
        if self.out and not self.out.closed:
            self.out.close()

def main():
    #if len(sys.argv) != 2:
    #    print("Usage: python vm_step6_skeleton.py Prog.vm")
    #    sys.exit(1)
    sys.argv = ['vm_step6_skeleton.py', 'test.vm']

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

        elif ctype == "C_LABEL":
            label = parser.arg1()
            writer.write_label(label)

        elif ctype == "C_GOTO":
            label = parser.arg1()
            writer.write_goto(label)

        elif ctype == "C_IF":
            label = parser.arg1()
            writer.write_if(label)

        else:
            raise NotImplementedError(f"Step6 未対応: {ctype}")

    writer.close()
    print(f"出力しました: {output_path}")

if __name__ == "__main__":
    main()

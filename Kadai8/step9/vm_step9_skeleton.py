"""
Step9: 関数リターン（return）の実装
step8までの機能を含む
"""

import sys
from pathlib import Path

from parser_step9_answer import Parser

class CodeWriter:
    def __init__(self, output_path: Path, file_name: str):
        self.out = output_path.open("w", encoding="utf-8")
        self.file_name = file_name
        self.cmp_counter = 0
        self.current_function = None
        self.call_counter = 0

    def _w(self, line: str):
        self.out.write(line + "\n")

    def push_d(self):
        """Dレジスタの内容をスタックにpush"""
        # Step8で実装済み
        self._w("@SP")
        self._w("A=M")
        self._w("M=D")
        self._w("@SP")
        self._w("M=M+1")

    def pop_to_d(self):
        """スタックからpopしてDに格納"""
        # Step8で実装済み
        self._w("@SP")
        self._w("AM=M-1")
        self._w("D=M")

    def write_push_constant(self, value: int):
        """constantセグメントのpush"""
        # Step8で実装済み
        self._w(f"@{value}")
        self._w("D=A")
        self.push_d()

    def write_arithmetic(self, command: str):
        """算術コマンドの実装"""
        # Step8で実装済み（参考として残す）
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
        # Step8で実装済み（参考として残す）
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
        # Step8で実装済み（参考として残す）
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
        # Step8で実装済み（参考として残す）
        if self.current_function:
            full_label = f"{self.current_function}${label}"
        else:
            full_label = f"{self.file_name}${label}"
        self._w(f"({full_label})")

    def write_goto(self, label: str):
        """goto コマンド: 無条件ジャンプ"""
        # Step8で実装済み（参考として残す）
        if self.current_function:
            full_label = f"{self.current_function}${label}"
        else:
            full_label = f"{self.file_name}${label}"
        self._w(f"@{full_label}")
        self._w("0;JMP")

    def write_if(self, label: str):
        """if-goto コマンド: 条件付きジャンプ"""
        # Step8で実装済み（参考として残す）
        self.pop_to_d()
        if self.current_function:
            full_label = f"{self.current_function}${label}"
        else:
            full_label = f"{self.file_name}${label}"
        self._w(f"@{full_label}")
        self._w("D;JNE")

    def write_function(self, func_name: str, n_locals: int):
        """function コマンド: 関数を定義"""
        # Step8で実装済み（参考として残す）
        self.current_function = func_name
        self._w(f"({func_name})")

        for _ in range(n_locals):
            self._w("@0")
            self._w("D=A")
            self.push_d()

    def write_call(self, func_name: str, n_args: int):
        """call コマンド: 関数を呼び出す"""
        # Step8で実装済み（参考として残す）
        return_label = f"{func_name}$ret.{self.call_counter}"
        self.call_counter += 1

        self._w(f"@{return_label}")
        self._w("D=A")
        self.push_d()

        for seg in ("LCL", "ARG", "THIS", "THAT"):
            self._w(f"@{seg}")
            self._w("D=M")
            self.push_d()

        self._w("@SP")
        self._w("D=M")
        self._w(f"@{n_args}")
        self._w("D=D-A")
        self._w("@5")
        self._w("D=D-A")
        self._w("@ARG")
        self._w("M=D")

        self._w("@SP")
        self._w("D=M")
        self._w("@LCL")
        self._w("M=D")

        self._w(f"@{func_name}")
        self._w("0;JMP")

        self._w(f"({return_label})")

    def write_return(self):
        """return コマンド: 関数から戻る"""
        # TODO:
        # 1. FRAME = LCL → R13（一時保存用レジスタ）
        # 2. RET = *(FRAME - 5) → R14（戻りアドレス）
        # 3. *ARG = pop()（戻り値を呼び出し元の引数位置に配置）
        # 4. SP = ARG + 1（スタックポインタを復元）
        # 5. THAT = *(FRAME - 1)（呼び出し元のTHATを復元）
        # 6. THIS = *(FRAME - 2)（呼び出し元のTHISを復元）
        # 7. ARG = *(FRAME - 3)（呼び出し元のARGを復元）
        # 8. LCL = *(FRAME - 4)（呼び出し元のLCLを復元）
        # 9. goto RET（戻りアドレスにジャンプ）
        # ヒント: R13とR14を一時保存用レジスタとして使用
        
        
        #1. R13 = LCL
        self._w("@LCL")
        self._w("D=M")  # D = M[LCL]
        self._w("@R13")  # A = R13
        self._w("M=D")  # M[R13] = M[LCL]  (D=FRAME=LCL)
        
        #2. R14 = *(FRAME - 5)  (FRAME-5の値)
        self._w("@5")  # A = 5
        self._w("A=D-A")  # A = FRAME - 5
        self._w("D=M")  # D = M[FRAME - 5] = *(FRAME - 5)
        self._w("@R14")  # A = R14
        self._w("M=D")  # M[R14] = (M[R13] - 5)
        
        
        #3. *ARG = pop()
        self.pop_to_d()
        self._w("@ARG")
        self._w("A=M")  # M[ARG] ARGの値(=ARGが指すポインタ)をAに代入
        self._w("M=D")  # ARGの実体の場所にD(popしたもの)を代入
        
        #4. SP = ARG + 1
        self._w("@ARG")
        self._w("D=M+1")
        self._w("@SP")
        self._w("M=D")
        
        #5. THAT = *(FRAME - 1)
        self._w("@R13")  
        self._w("D=M-1")  # D = M[R13] - 1
        self._w("A=D")  # A = M[R13] - 1  # AはR13が指す場所-1の場所のアドレス
        self._w("D=M")  # D = M[R13 - 1]  # DにR13が指す場所-1の場所の値を入れる
        self._w("@THAT")  # A = THAT
        self._w("M=D")  # M[THAT] = (M[R13] - 1)
        
        
        #6. THIS = *(FRAME - 2)
        self._w("@R13")
        self._w("D=M")  # D = M[R13]
        self._w("@2")  # A = 2
        self._w("A=D-A")  # A = M[R13] - 2
        self._w("D=M")  # D = M[R13 - 2]  # DにR13が指す場所-2の場所の値を入れる
        self._w("@THIS")  # A = THIS
        self._w("M=D")  # M[THIS] = (M[R13] - 2)
        
        #7. ARG = *(FRAME - 3)
        self._w("@R13")
        self._w("D=M")  # D = M[R13]
        self._w("@3")  # A = 3
        self._w("A=D-A")  # A = M[R13] - 3
        self._w("D=M")  # D = M[R13 - 3]  # DにR13が指す場所-2の場所の値を入れる
        self._w("@ARG")  # A = THIS
        self._w("M=D")  # M[THIS] = (M[R13] - 3)
        
        #8. LCL = *(FRAME - 4)
        self._w("@R13")
        self._w("D=M")
        self._w("@4")
        self._w("A=D-A")
        self._w("D=M")
        self._w("@LCL")
        self._w("M=D")
        
        #9. goto RET
        self._w("@R14")
        self._w("A=M")
        self._w("0;JMP")
        


    def close(self):
        if self.out and not self.out.closed:
            self.out.close()

def main():
    #if len(sys.argv) != 2:
    #    print("Usage: python vm_step9_skeleton.py Prog.vm")
    #    sys.exit(1)
    sys.argv = ['vm_step9_skeleton.py', 'test.vm']
    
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

        elif ctype == "C_FUNCTION":
            func_name = parser.arg1()
            n_locals = parser.arg2()
            writer.write_function(func_name, n_locals)

        elif ctype == "C_CALL":
            func_name = parser.arg1()
            n_args = parser.arg2()
            writer.write_call(func_name, n_args)

        elif ctype == "C_RETURN":
            writer.write_return()

        else:
            raise NotImplementedError(f"Step9 未対応: {ctype}")

    writer.close()
    print(f"出力しました: {output_path}")

if __name__ == "__main__":
    main()

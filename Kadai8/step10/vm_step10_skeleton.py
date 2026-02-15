"""
Step10: ブートストラップと多ファイル対応
step9までの機能を含む完全版
"""

import sys
from pathlib import Path

from parser_step10_answer import Parser

class CodeWriter:
    def __init__(self, output_path: Path):
        self.out = output_path.open("w", encoding="utf-8")
        self.file_name = None
        self.cmp_counter = 0
        self.current_function = None
        self.call_counter = 0

    def _w(self, line: str):
        self.out.write(line + "\n")

    def push_d(self):
        """Dレジスタの内容をスタックにpush"""
        # Step9で実装済み
        self._w("@SP")
        self._w("A=M")
        self._w("M=D")
        self._w("@SP")
        self._w("M=M+1")

    def pop_to_d(self):
        """スタックからpopしてDに格納"""
        # Step9で実装済み
        self._w("@SP")
        self._w("AM=M-1")
        self._w("D=M")

    def write_push_constant(self, value: int):
        """constantセグメントのpush"""
        # Step9で実装済み
        self._w(f"@{value}")
        self._w("D=A")
        self.push_d()

    def set_file_name(self, file_name: str):
        """ファイル名を設定（static変数の名前空間用）"""
        # TODO: self.file_name と self.current_function を設定
        self.file_name = file_name
        self.current_function = "ここにトラップ1"

    def write_arithmetic(self, command: str):
        """算術コマンドの実装"""
        # Step9で実装済み（参考として残す）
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
        # Step9で実装済み（参考として残す）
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
        # Step9で実装済み（参考として残す）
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
        # Step9で実装済み（参考として残す）
        if self.current_function:
            full_label = f"{self.current_function}${label}"
        else:
            full_label = f"{self.file_name}${label}"
        self._w(f"({full_label})")

    def write_goto(self, label: str):
        """goto コマンド: 無条件ジャンプ"""
        # Step9で実装済み（参考として残す）
        if self.current_function:
            full_label = f"{self.current_function}${label}"
        else:
            full_label = f"{self.file_name}${label}"
        self._w(f"@{full_label}")
        self._w("0;JMP")

    def write_if(self, label: str):
        """if-goto コマンド: 条件付きジャンプ"""
        # Step9で実装済み（参考として残す）
        self.pop_to_d()
        if self.current_function:
            full_label = f"{self.current_function}${label}"
        else:
            full_label = f"{self.file_name}${label}"
        self._w(f"@{full_label}")
        self._w("D;JNE")

    def write_function(self, func_name: str, n_locals: int):
        """function コマンド: 関数を定義"""
        # Step9で実装済み（参考として残す）
        self.current_function = func_name
        self._w(f"({func_name})")

        for _ in range(n_locals):
            self._w("@0")
            self._w("D=A")
            self.push_d()

    def write_call(self, func_name: str, n_args: int):
        """call コマンド: 関数を呼び出す"""
        # Step9で実装済み（参考として残す）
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
        # Step9で実装済み（参考として残す）
        self._w("@LCL")
        self._w("D=M")
        self._w("@R13")
        self._w("M=D")

        self._w("@5")
        self._w("A=D-A")
        self._w("D=M")
        self._w("@R14")
        self._w("M=D")

        self.pop_to_d()
        self._w("@ARG")
        self._w("A=M")
        self._w("M=D")

        self._w("@ARG")
        self._w("D=M+1")
        self._w("@SP")
        self._w("M=D")

        self._w("@R13")
        self._w("D=M-1")
        self._w("A=D")
        self._w("D=M")
        self._w("@THAT")
        self._w("M=D")

        self._w("@R13")
        self._w("D=M")
        self._w("@2")
        self._w("A=D-A")
        self._w("D=M")
        self._w("@THIS")
        self._w("M=D")

        self._w("@R13")
        self._w("D=M")
        self._w("@3")
        self._w("A=D-A")
        self._w("D=M")
        self._w("@ARG")
        self._w("M=D")

        self._w("@R13")
        self._w("D=M")
        self._w("@4")
        self._w("A=D-A")
        self._w("D=M")
        self._w("@LCL")
        self._w("M=D")

        self._w("@R14")
        self._w("A=M")
        self._w("0;JMP")

    def write_init(self):
        """ブートストラップコード: SP=256, call Sys.init 0"""
        # 1. SP = 256
        # 2. call Sys.init 0（write_call()を使用）
        
        #1. SP = 256
        self._w("@256")
        self._w("D=A")
        self._w("@SP")
        self._w("M=D")
        
        
        #2. call Sys.init 0
        self.write_call("Sys.init", 0)

    def close(self):
        if self.out and not self.out.closed:
            self.out.close()

def main():
    #if len(sys.argv) < 2:
    #    print("Usage: python vm_step10_skeleton.py Prog.vm [Prog2.vm ...]")
    #    sys.exit(1)
    sys.argv = ['vm_step10_skeleton.py', 'Sys.vm', 'Main.vm']


    # 1. 複数の.vmファイルを受け取る（sys.argv[1:]）
    # 2. 出力ファイル名を決定（最初の.vmファイル名に基づく）
    # 3. CodeWriterを作成
    # 4. 最初に1回だけブートストラップコードを出力（write_init()）
    # 5. 各.vmファイルを処理
    #    - ファイル名を設定（set_file_name()）
    #    - Parserを作成してすべてのコマンドを処理
    #    - すべてのVMコマンド（push/pop/算術/label/goto/if-goto/function/call/return）を処理
    # 6. ファイルを閉じる
    
    #1. vmファイル受取
    vm_files = sys.argv[1:]
    
    #2. 出力ファイル名決定
    export_file_name = vm_files[0].rsplit(".", 1)[0]

    
    #3. CodeWriter作成
    code_writer = CodeWriter(Path(export_file_name + ".asm"))
    
    #4. ブートストラップコード出力
    code_writer.write_init()
    
    #5. vmファイル処理
    for vm_file in vm_files:
        # ファイル名を設定（set_file_name()）
        vm_file_path = Path(vm_file)
        file_name = vm_file_path.name
        code_writer.set_file_name(file_name)
        
        # Parserを作成してすべてのコマンドを処理
        parser = Parser(vm_file_path)
        while parser.has_more_commands():
            parser.advance()
            ctype = parser.command_type()
    
            if ctype == "C_PUSH":
                segment = parser.arg1()
                index = parser.arg2()
                code_writer.write_push(segment, index)
    
            elif ctype == "C_POP":
                segment = parser.arg1()
                index = parser.arg2()
                code_writer.write_pop(segment, index)
    
            elif ctype == "C_ARITHMETIC":
                command = parser.arg1()
                code_writer.write_arithmetic(command)
    
            elif ctype == "C_LABEL":
                label = parser.arg1()
                code_writer.write_label(label)
    
            elif ctype == "C_GOTO":
                label = parser.arg1()
                code_writer.write_goto(label)
    
            elif ctype == "C_IF":
                label = parser.arg1()
                code_writer.write_if(label)
    
            elif ctype == "C_FUNCTION":
                func_name = parser.arg1()
                n_locals = parser.arg2()
                code_writer.write_function(func_name, n_locals)
    
            elif ctype == "C_CALL":
                func_name = parser.arg1()
                n_args = parser.arg2()
                code_writer.write_call(func_name, n_args)
    
            elif ctype == "C_RETURN":
                code_writer.write_return()
    
            else:
                raise NotImplementedError(f"Step10 未対応: {ctype}")
    
        # code_writer.close()
    code_writer.close()
    print(f"出力しました: {export_file_name}")

if __name__ == "__main__":

    main()

"""
Step12: クラスとメソッドのコード生成
コンストラクタ、メソッド、フィールド変数のVMコード生成を実装する
"""

import sys
from pathlib import Path

# モジュールパスの設定（親ディレクトリを追加）
script_dir = Path(__file__).parent
parent_dir = script_dir.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

from step11.compilation_engine_vm_step11_skeleton import CompilationEngineVMStep11


class CompilationEngineVMStep12(CompilationEngineVMStep11):
    def compileSubroutine(self):
        """<subroutineDec> ::= ('constructor'|'function'|'method') <returnType> <subroutineName> '(' <parameterList> ')' <subroutineBody>"""
        # TODO:
        # - startSubroutine() を呼ぶ
        # - constructor/function/method の種類を保持
        # - method の場合、this を arg 0 として定義（SymbolTable.define）
        # - returnType / subroutineName / parameterList / subroutineBody を処理
        self.symbol_table.startSubroutine()
        self.current_subroutine_kind = self.tokenizer.keyword()
        self.tokenizer.advance()
        if self.current_subroutine_kind == "method":
            self.symbol_table.define("this", self.current_class_name, "arg")
        self._getType()
        self.tokenizer.advance()
        self.current_subroutine_name = self.tokenizer.identifier()
        self.tokenizer.advance()
        self.tokenizer.advance()  # '('
        self.compileParameterList()
        self.tokenizer.advance()  # ')'
        self.compileSubroutineBody()

    def compileSubroutineBody(self):
        """<subroutineBody> ::= '{' <varDec>* <statements> '}'（コンストラクタ/メソッドで this を設定）"""
        # TODO:
        # - '{' を読み飛ばす
        # - varDec を数えて nLocals を計算し、function コマンドを出力
        # - constructor の場合: フィールド数ぶん Memory.alloc して pointer 0 に設定
        # - method の場合: argument 0 を pointer 0 に設定
        # - statements を処理し '}' を読み飛ばす
        self.tokenizer.advance()  # '{'
        n_locals = 0
        while (self.tokenizer.tokenType() == "KEYWORD" and self.tokenizer.keyword() == "var"):
            n_locals += self.compileVarDec()
        full_name = f"{self.current_class_name}.{self.current_subroutine_name}"
        self.vm_writer.writeFunction(full_name, n_locals)
        if self.current_subroutine_kind == "constructor":
            n_fields = self.symbol_table.varCount("field")
            self.vm_writer.writePush("constant", n_fields)
            self.vm_writer.writeCall("Memory.alloc", 1)
            self.vm_writer.writePop("pointer", 0)
        elif self.current_subroutine_kind == "method":
            self.vm_writer.writePush("argument", 0)
            self.vm_writer.writePop("pointer", 0)
        self.compileStatements()
        self.tokenizer.advance()  # '}'


if __name__ == "__main__":
    # if len(sys.argv) != 2:
    #     print("Usage: python compilation_engine_vm_step12_skeleton.py Prog.jack")
    #     sys.exit(1)
    # 引数が無い場合は test.jack を使う（授業用の簡易実行）
    if len(sys.argv) != 2:
        sys.argv = [sys.argv[0], "test.jack"]

    input_path = sys.argv[1]
    
    # パスの解決
    input_path_obj = Path(input_path)
    if not input_path_obj.is_absolute():
        # 相対パスの場合、まず現在の作業ディレクトリ基準で確認
        if input_path_obj.exists():
            input_path = str(input_path_obj.resolve())
        else:
            # 見つからない場合、スクリプトのディレクトリ基準で確認
            script_dir = Path(__file__).parent
            script_based_path = script_dir / input_path
            if script_based_path.exists():
                input_path = str(script_based_path.resolve())
            else:
                # それでも見つからない場合は元のパスを使用（エラーは後で発生）
                input_path = str(input_path_obj)

    output_path = input_path.replace(".jack", ".vm")

    engine = CompilationEngineVMStep12(input_path, output_path)
    print(f"出力しました: {output_path}")


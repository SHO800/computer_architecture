"""
Step11: 関数呼び出しのコード生成
do文とreturn文、サブルーチン呼び出しのVMコード生成を実装する
"""

import sys
from pathlib import Path

# モジュールパスの設定（親ディレクトリを追加）
script_dir = Path(__file__).parent
parent_dir = script_dir.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

from step10.compilation_engine_vm_step10_skeleton import CompilationEngineVMStep10


class CompilationEngineVMStep11(CompilationEngineVMStep10):
    def compileDo(self):
        """<doStatement> ::= 'do' <subroutineCall> ';'"""
        # TODO:
        # - 'do' を読み飛ばす
        # - サブルーチン呼び出しをコンパイル
        # - ';' を読み飛ばす
        # - 戻り値（スタック先頭）を捨てる（temp 0 へ pop）
        self.tokenizer.advance()  # 'do'
        self.compileSubroutineCall()
        self.tokenizer.advance()  # ';'
        self.vm_writer.writePop("temp", 0)

    def compileSubroutineCall(self, name1=None):
        """<subroutineCall> ::= ... （メソッド/関数呼び出し）"""
        # TODO:
        # <subroutineCall> ::= <subroutineName> '(' <expressionList> ')'
        #                  | ( <className> | <varName> ) '.' <subroutineName> '(' <expressionList> ')'
        #
        # - name1 が None のときは tokenizer から識別子を読む
        # - '.' があるかで呼び出し形式を分岐
        # - 変数.メソッド の場合は「オブジェクト参照」を先に push して引数に含める
        # - 同一クラス内の method 呼び出しは this を push（argument 0）
        # - expressionList の個数を数えて call の nArgs に加える
        if name1 is None:
            name1 = self.tokenizer.identifier()
            self.tokenizer.advance()
        
        nArgs = 0
        
        if self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == '.':
            self.tokenizer.advance()  # '.'
            subroutine_name = self.tokenizer.identifier()
            self.tokenizer.advance()
            
            kind = self.symbol_table.kindOf(name1)
            if kind is not None:
                index = self.symbol_table.indexOf(name1)
                segment = self._kindToSegment(kind)
                self.vm_writer.writePush(segment, index)
                obj_type = self.symbol_table.typeOf(name1)
                call_name = f"{obj_type}.{subroutine_name}"
                nArgs = 1
            else:
                call_name = f"{name1}.{subroutine_name}"
        else:
            call_name = f"{self.current_class_name}.{name1}"
        
        self.tokenizer.advance()  # '('
        nArgs += self.compileExpressionList()
        self.tokenizer.advance()  # ')'
        
        self.vm_writer.writeCall(call_name, nArgs)

    def compileReturn(self):
        """<returnStatement> ::= 'return' [ <expression> ] ';'"""
        # TODO:
        # - 'return' を読み飛ばす
        # - ';' でないなら <expression> をコンパイル（戻り値をスタックへ）
        # - ';' のみなら void なので 0 を push
        # - return を出力
        self.tokenizer.advance()  # 'return'
        if (self.tokenizer.tokenType() != "SYMBOL" or self.tokenizer.symbol() != ';'):
            self.compileExpression()
        else:
            self.vm_writer.writePush("constant", 0)
        self.tokenizer.advance()  # ';'
        self.vm_writer.writeReturn()

    def compileTerm(self):
        """<term>（Step11: メソッド/関数呼び出しを追加）"""
        # TODO:
        # Step9 の compileTerm に「関数/メソッド呼び出し」(name '(' ... / name '.' name '(' ...) を追加する
        ttype = self.tokenizer.tokenType()
        if ttype == "INT_CONST":
            val = self.tokenizer.intVal()
            self.vm_writer.writePush("constant", val)
            self.tokenizer.advance()
        elif ttype == "STRING_CONST":
            val = self.tokenizer.stringVal()
            self.vm_writer.writePush("constant", len(val))
            self.vm_writer.writeCall("String.new", 1)
            for c in val:
                self.vm_writer.writePush("constant", ord(c))
                self.vm_writer.writeCall("String.appendChar", 2)
            self.tokenizer.advance()
        elif ttype == "KEYWORD":
            keyword = self.tokenizer.keyword()
            if keyword == "true":
                self.vm_writer.writePush("constant", 0)
                self.vm_writer.writeArithmetic("not")
            elif keyword == "false" or keyword == "null":
                self.vm_writer.writePush("constant", 0)
            elif keyword == "this":
                self.vm_writer.writePush("pointer", 0)
            self.tokenizer.advance()
        elif ttype == "IDENTIFIER":
            name = self.tokenizer.identifier()
            self.tokenizer.advance()
            if self.tokenizer.tokenType() == "SYMBOL":
                sym = self.tokenizer.symbol()
                if sym == '[':
                    self.tokenizer.advance()
                    self.compileExpression()
                    self.tokenizer.advance()  # ']'
                    kind = self.symbol_table.kindOf(name)
                    index = self.symbol_table.indexOf(name)
                    segment = self._kindToSegment(kind)
                    self.vm_writer.writePush(segment, index)
                    self.vm_writer.writeArithmetic("add")
                    self.vm_writer.writePop("pointer", 1)
                    self.vm_writer.writePush("that", 0)
                elif sym == '.' or sym == '(':
                    self.compileSubroutineCall(name)
                else:
                    kind = self.symbol_table.kindOf(name)
                    index = self.symbol_table.indexOf(name)
                    segment = self._kindToSegment(kind)
                    self.vm_writer.writePush(segment, index)
            else:
                kind = self.symbol_table.kindOf(name)
                index = self.symbol_table.indexOf(name)
                segment = self._kindToSegment(kind)
                self.vm_writer.writePush(segment, index)
        elif ttype == "SYMBOL":
            sym = self.tokenizer.symbol()
            if sym == '(':
                self.tokenizer.advance()
                self.compileExpression()
                self.tokenizer.advance()  # ')'
            elif sym in ['-', '~']:
                self.tokenizer.advance()
                self.compileTerm()
                if sym == '-':
                    self.vm_writer.writeArithmetic("neg")
                elif sym == '~':
                    self.vm_writer.writeArithmetic("not")


if __name__ == "__main__":
    # if len(sys.argv) != 2:
    #     print("Usage: python compilation_engine_vm_step11_skeleton.py Prog.jack")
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

    engine = CompilationEngineVMStep11(input_path, output_path)
    print(f"出力しました: {output_path}")


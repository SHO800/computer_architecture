"""
Step11: 関数呼び出しのコード生成
do文とreturn文、サブルーチン呼び出しのVMコード生成を実装する
"""

import sys
from step10.compilation_engine_vm_step10_answer import CompilationEngineVMStep10


class CompilationEngineVMStep11(CompilationEngineVMStep10):
    def compileDo(self):
        """
        <doStatement> ::= 'do' <subroutineCall> ';'
        """
        # TODO:
        # 1. 'do' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. <subroutineCall> を処理
        #    ヒント: self.compileSubroutineCall()
        
        # 3. ';' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 4. 戻り値を破棄（pop temp 0）
        #    ヒント: self.vm_writer.writePop("temp", 0)
        pass

    def compileSubroutineCall(self, name1=None):
        """
        <subroutineCall> ::= <subroutineName> '(' <expressionList> ')' | ( <className> | <varName> ) '.' <subroutineName> '(' <expressionList> ')'
        
        Args:
            name1: 識別子が既に読み込まれている場合に渡す（compileTermから呼ばれる場合）
        """
        # TODO:
        # 1. name1が渡されていない場合（compileDoから呼ばれた場合）は読み込む
        #    ヒント:
        #       if name1 is None:
        #           name1 = self.tokenizer.identifier()
        #           self.tokenizer.advance()
        #       n_args = 0
        
        # 2. 次のトークンが '.' か '(' かを判定
        #    ヒント:
        #       if (self.tokenizer.tokenType() == "SYMBOL" and
        #           self.tokenizer.symbol() == '.'):
        #           # メソッド呼び出しまたは静的メソッド呼び出し
        #       else:
        #           # 関数呼び出し（同じクラス内）
        
        # 3. メソッド呼び出しの場合（'.' がある場合）:
        #    ヒント:
        #       self.tokenizer.advance()  # '.'
        #       name2 = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        #       # name1が変数かクラス名かを判定
        #       kind = self.symbol_table.kindOf(name1)
        #       if kind is not None:
        #           # オブジェクトのメソッド呼び出し
        #           segment = self._kindToSegment(kind)
        #           index = self.symbol_table.indexOf(name1)
        #           self.vm_writer.writePush(segment, index)  # オブジェクト参照をpush
        #           n_args = 1
        #           class_name = self.symbol_table.typeOf(name1)
        #           full_name = f"{class_name}.{name2}"
        #       else:
        #           # 静的メソッド呼び出しまたはコンストラクタ呼び出し
        #           full_name = f"{name1}.{name2}"
        
        # 4. 関数呼び出しの場合（同じクラス内、'.' がない場合）:
        #    ヒント:
        #       if self.current_subroutine_kind == "method":
        #           # メソッド内から呼ぶ場合、this（argument 0）を渡す
        #           self.vm_writer.writePush("argument", 0)
        #           n_args = 1
        #       elif self.current_subroutine_kind == "constructor":
        #           # コンストラクタ内から呼ぶ場合、this（pointer 0）を渡す
        #           self.vm_writer.writePush("pointer", 0)
        #           n_args = 1
        #       full_name = f"{self.current_class_name}.{name1}"
        
        # 5. '(' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 6. <expressionList> を処理（引数の数を取得）
        #    ヒント: n_args += self.compileExpressionList()
        
        # 7. ')' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 8. call コマンドを出力
        #    ヒント: self.vm_writer.writeCall(full_name, n_args)
        pass

    def compileReturn(self):
        """
        <returnStatement> ::= 'return' [ <expression> ] ';'
        """
        # TODO:
        # 1. 'return' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. [ <expression> ] を処理（次のトークンが ';' でなければ式がある）
        #    ヒント:
        #       if (self.tokenizer.tokenType() != "SYMBOL" or
        #           self.tokenizer.symbol() != ';'):
        #           self.compileExpression()
        
        # 3. 式がない場合、0をpush（void関数の場合）
        #    ヒント:
        #       else:
        #           self.vm_writer.writePush("constant", 0)
        
        # 4. ';' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 5. return コマンドを出力
        #    ヒント: self.vm_writer.writeReturn()
        pass

    def compileTerm(self):
        """
        <term> ::= ... (Step11で拡張: メソッド呼び出しと関数呼び出しの処理を追加)
        """
        # TODO:
        # Step9のcompileTerm()をオーバーライドして、メソッド呼び出しと関数呼び出しの処理を追加
        # ヒント:
        #   ttype = self.tokenizer.tokenType()
        #   # ... (Step9の実装と同じ) ...
        #   elif ttype == "IDENTIFIER":
        #       name = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        #       if self.tokenizer.tokenType() == "SYMBOL":
        #           sym = self.tokenizer.symbol()
        #           if sym == '[':
        #               # 配列アクセス（Step9と同じ）
        #               # ...
        #           elif sym == '.':
        #               # メソッド呼び出し（識別子は既に読み込まれている）
        #               self.compileSubroutineCall(name)  # nameを渡す
        #           elif sym == '(':
        #               # 関数呼び出し（識別子は既に読み込まれている）
        #               self.compileSubroutineCall(name)  # nameを渡す
        #           else:
        #               # 変数（Step9と同じ）
        #               # ...
        pass


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_vm_step11_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".vm")

    engine = CompilationEngineVMStep11(input_path, output_path)
    print(f"出力しました: {output_path}")


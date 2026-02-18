"""
Step10: 制御構文のコード生成
if文とwhile文のVMコード生成を実装する
"""

import sys
from pathlib import Path

# モジュールパスの設定（親ディレクトリを追加）
script_dir = Path(__file__).parent
parent_dir = script_dir.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

from step9.compilation_engine_vm_step9_skeleton import CompilationEngineVMStep9


class CompilationEngineVMStep10(CompilationEngineVMStep9):
    def compileIf(self):
        """<ifStatement> ::= 'if' '(' <expression> ')' '{' <statements> '}' [ 'else' '{' <statements> '}' ]"""
        # TODO:
        # - label_true/label_false/label_end を用意
        # - '(' <expression> ')' を評価して分岐
        # - then 部分 / else 部分を VM ラベルで表現
        #
        label_true = f"IF_TRUE_{self.label_counter}"
        label_false = f"IF_FALSE_{self.label_counter}"
        label_end = f"IF_END_{self.label_counter}"
        self.label_counter += 1

        self.tokenizer.advance()  # 'if'
        self.tokenizer.advance()  # '('
        self.compileExpression()
        self.tokenizer.advance()  # ')'
        
        self.vm_writer.writeArithmetic("not")
        self.vm_writer.writeIf(label_false)
        self.vm_writer.writeLabel(label_true)
        
        self.tokenizer.advance()  # '{'
        self.compileStatements()
        self.tokenizer.advance()  # '}'
        
        if (self.tokenizer.tokenType() == "KEYWORD" and
            self.tokenizer.keyword() == "else"):
            self.vm_writer.writeGoto(label_end)
            self.vm_writer.writeLabel(label_false)
            self.tokenizer.advance()  # 'else'
            self.tokenizer.advance()  # '{'
            self.compileStatements()
            self.tokenizer.advance()  # '}'
            self.vm_writer.writeLabel(label_end)
        else:
            self.vm_writer.writeLabel(label_false)

    def compileWhile(self):
        """<whileStatement> ::= 'while' '(' <expression> ')' '{' <statements> '}'"""
        # TODO:
        # - label_exp/label_end を用意
        # - label_exp を出力して条件式を評価
        # - 条件が偽なら label_end へ
        # - 本体 statements を出力
        # - ループ先頭へ戻る goto と終了ラベルを出力
        label_exp = f"WHILE_EXP_{self.label_counter}"
        label_end = f"WHILE_END_{self.label_counter}"
        self.label_counter += 1

        self.tokenizer.advance()  # 'while'
        self.vm_writer.writeLabel(label_exp)
        self.tokenizer.advance()  # '('
        self.compileExpression()
        self.tokenizer.advance()  # ')'
        
        self.vm_writer.writeArithmetic("not")
        self.vm_writer.writeIf(label_end)
        
        self.tokenizer.advance()  # '{'
        self.compileStatements()
        self.tokenizer.advance()  # '}'
        
        self.vm_writer.writeGoto(label_exp)
        self.vm_writer.writeLabel(label_end)


if __name__ == "__main__":
    # if len(sys.argv) != 2:
    #     print("Usage: python compilation_engine_vm_step10_skeleton.py Prog.jack")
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

    engine = CompilationEngineVMStep10(input_path, output_path)
    print(f"出力しました: {output_path}")


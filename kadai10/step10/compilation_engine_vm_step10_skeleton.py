"""
Step10: 制御構文のコード生成
if文とwhile文のVMコード生成を実装する
"""

import sys
from step9.compilation_engine_vm_step9_answer import CompilationEngineVMStep9


class CompilationEngineVMStep10(CompilationEngineVMStep9):
    def compileIf(self):
        """
        <ifStatement> ::= 'if' '(' <expression> ')' '{' <statements> '}' [ 'else' '{' <statements> '}' ]
        """
        # TODO:
        # 1. 'if' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. '(' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 3. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 4. ')' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 5. 条件が真なら label_true にジャンプ（not + if-goto）
        #    ヒント:
        #       label_true = f"IF_TRUE_{self.label_counter}"
        #       label_false = f"IF_FALSE_{self.label_counter}"
        #       label_end = f"IF_END_{self.label_counter}"
        #       self.label_counter += 1
        #       self.vm_writer.writeArithmetic("not")  # 条件を反転
        #       self.vm_writer.writeIf(label_false)  # 偽ならfalseラベルへ
        
        # 6. '{' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 7. <statements> を処理（label_true を定義）
        #    ヒント:
        #       self.vm_writer.writeLabel(label_true)
        #       self.compileStatements()
        
        # 8. '}' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 9. [ 'else' '{' <statements> '}' ] を処理
        #    ヒント:
        #       if (self.tokenizer.tokenType() == "KEYWORD" and
        #           self.tokenizer.keyword() == "else"):
        #           self.vm_writer.writeGoto(label_end)  # else節の後にジャンプ
        #           self.vm_writer.writeLabel(label_false)
        #           self.tokenizer.advance()  # 'else'
        #           self.tokenizer.advance()  # '{'
        #           self.compileStatements()
        #           self.tokenizer.advance()  # '}'
        #           self.vm_writer.writeLabel(label_end)
        #       else:
        #           self.vm_writer.writeLabel(label_false)
        pass

    def compileWhile(self):
        """
        <whileStatement> ::= 'while' '(' <expression> ')' '{' <statements> '}'
        """
        # TODO:
        # 1. 'while' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. label_exp を定義（条件評価の開始点）
        #    ヒント:
        #       label_exp = f"WHILE_EXP_{self.label_counter}"
        #       label_end = f"WHILE_END_{self.label_counter}"
        #       self.label_counter += 1
        #       self.vm_writer.writeLabel(label_exp)
        
        # 3. '(' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 4. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 5. ')' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 6. 条件が偽なら label_end にジャンプ（not + if-goto）
        #    ヒント:
        #       self.vm_writer.writeArithmetic("not")
        #       self.vm_writer.writeIf(label_end)
        
        # 7. '{' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 8. <statements> を処理
        #    ヒント: self.compileStatements()
        
        # 9. '}' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 10. label_exp に戻る（goto）
        #     ヒント: self.vm_writer.writeGoto(label_exp)
        
        # 11. label_end を定義
        #     ヒント: self.vm_writer.writeLabel(label_end)
        pass


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_vm_step10_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".vm")

    engine = CompilationEngineVMStep10(input_path, output_path)
    print(f"出力しました: {output_path}")


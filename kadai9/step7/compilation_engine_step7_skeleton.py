"""
Step7: 構文解析の完成
compileDo、compileReturn、compileExpressionListを実装して構文解析を完成させる
"""

import sys
from step6.compilation_engine_step6_answer import CompilationEngineStep6


class CompilationEngineStep7(CompilationEngineStep6):
    def compileDo(self):
        """
        <doStatement> ::= 'do' <subroutineCall> ';'
        """
        self.write_open_tag("doStatement")

        # TODO:
        # 1. 'do' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 2. <subroutineCall> を処理
        #    <subroutineName> または (<className> | <varName>) '.' <subroutineName>
        #    ヒント:
        #       self.write_current_token(); self.tokenizer.advance()  # 最初の識別子
        #       if (self.tokenizer.tokenType() == "SYMBOL" and 
        #           self.tokenizer.symbol() == '.'):
        #           # '.' <subroutineName>
        #           self.write_current_token(); self.tokenizer.advance()  # '.'
        #           self.write_current_token(); self.tokenizer.advance()  # <subroutineName>
        
        # 3. '(' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 4. <expressionList> を処理
        #    ヒント: self.compileExpressionList()
        
        # 5. ')' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 6. ';' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()

        self.write_close_tag("doStatement")

    def compileReturn(self):
        """
        <returnStatement> ::= 'return' [ <expression> ] ';'
        """
        self.write_open_tag("returnStatement")

        # TODO:
        # 1. 'return' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 2. [ <expression> ] を処理（次のトークンが ';' でなければ式がある）
        #    ヒント:
        #       if (self.tokenizer.tokenType() != "SYMBOL" or
        #           self.tokenizer.symbol() != ';'):
        #           self.compileExpression()
        
        # 3. ';' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()

        self.write_close_tag("returnStatement")

    def compileStatements(self):
        """
        <statements> ::= { <statement> }
        """
        self.write_open_tag("statements")

        # TODO:
        # 1. { <statement> } を処理（let, if, while, do, return で始まる限り繰り返し）
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "KEYWORD" and
        #              self.tokenizer.keyword() in ["let", "if", "while", "do", "return"]):
        #           keyword = self.tokenizer.keyword()
        #           if keyword == "let":
        #               self.compileLet()
        #           elif keyword == "if":
        #               self.compileIf()
        #           elif keyword == "while":
        #               self.compileWhile()
        #           elif keyword == "do":
        #               self.compileDo()
        #           elif keyword == "return":
        #               self.compileReturn()

        self.write_close_tag("statements")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_step7_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".xml")

    engine = CompilationEngineStep7(input_path, output_path)
    print(f"出力しました: {output_path}")


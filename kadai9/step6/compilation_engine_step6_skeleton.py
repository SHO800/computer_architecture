"""
Step6: 文の構文解析
compileLet、compileIf、compileWhileを実装する
"""

import sys
from step5.compilation_engine_step5_answer import CompilationEngineStep5


class CompilationEngineStep6(CompilationEngineStep5):
    def compileLet(self):
        """
        <letStatement> ::= 'let' <varName> [ '[' <expression> ']' ] '=' <expression> ';'
        """
        self.write_open_tag("letStatement")

        # TODO:
        # 1. 'let' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 2. <varName> を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 3. [ '[' <expression> ']' ] を処理（配列アクセスの場合）
        #    ヒント:
        #       if (self.tokenizer.tokenType() == "SYMBOL" and 
        #           self.tokenizer.symbol() == '['):
        #           self.write_current_token(); self.tokenizer.advance()  # '['
        #           self.compileExpression()  # <expression>
        #           self.write_current_token(); self.tokenizer.advance()  # ']'
        
        # 4. '=' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 5. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 6. ';' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()

        self.write_close_tag("letStatement")

    def compileIf(self):
        """
        <ifStatement> ::= 'if' '(' <expression> ')' '{' <statements> '}' [ 'else' '{' <statements> '}' ]
        """
        self.write_open_tag("ifStatement")

        # TODO:
        # 1. 'if' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 2. '(' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 3. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 4. ')' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 5. '{' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 6. <statements> を処理
        #    ヒント: self.compileStatements()
        
        # 7. '}' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 8. [ 'else' '{' <statements> '}' ] を処理（else節がある場合）
        #    ヒント:
        #       if (self.tokenizer.tokenType() == "KEYWORD" and
        #           self.tokenizer.keyword() == "else"):
        #           self.write_current_token(); self.tokenizer.advance()  # 'else'
        #           self.write_current_token(); self.tokenizer.advance()  # '{'
        #           self.compileStatements()
        #           self.write_current_token(); self.tokenizer.advance()  # '}'

        self.write_close_tag("ifStatement")

    def compileWhile(self):
        """
        <whileStatement> ::= 'while' '(' <expression> ')' '{' <statements> '}'
        """
        self.write_open_tag("whileStatement")

        # TODO:
        # 1. 'while' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 2. '(' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 3. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 4. ')' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 5. '{' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()
        
        # 6. <statements> を処理
        #    ヒント: self.compileStatements()
        
        # 7. '}' を処理
        #    ヒント: self.write_current_token(); self.tokenizer.advance()

        self.write_close_tag("whileStatement")

    def compileStatements(self):
        """
        <statements> ::= { <statement> }
        """
        self.write_open_tag("statements")

        # TODO:
        # 1. { <statement> } を処理（let, if, while で始まる限り繰り返し）
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "KEYWORD" and
        #              self.tokenizer.keyword() in ["let", "if", "while"]):
        #           keyword = self.tokenizer.keyword()
        #           if keyword == "let":
        #               self.compileLet()
        #           elif keyword == "if":
        #               self.compileIf()
        #           elif keyword == "while":
        #               self.compileWhile()

        self.write_close_tag("statements")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_step6_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".xml")

    engine = CompilationEngineStep6(input_path, output_path)
    print(f"出力しました: {output_path}")


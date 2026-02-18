"""
Step6: 文の構文解析
compileLet、compileIf、compileWhileを実装する
"""

import sys
import os
from pathlib import Path
# step1のモジュールをインポートできるようにパスを追加
step1_dir = Path(__file__).parent.parent / "step5"
sys.path.insert(0, str(step1_dir))
from compilation_engine_step5_skeleton import CompilationEngineStep5


class CompilationEngineStep6(CompilationEngineStep5):
    def compileLet(self):
        """
        <letStatement> ::= 'let' <varName> [ '[' <expression> ']' ] '=' <expression> ';'
        """
        self.write_open_tag("letStatement")

        # 'let'
        self.write_current_token()
        self.tokenizer.advance()
        
        # <varName>
        self.write_current_token()
        self.tokenizer.advance()
        
        # [ '[' <expression> ']' ]
        if (self.tokenizer.tokenType() == "SYMBOL" and 
            self.tokenizer.symbol() == '['):
            self.write_current_token()
            self.tokenizer.advance()  # '['
            self.compileExpression()  # <expression>
            self.write_current_token()
            self.tokenizer.advance()  # ']'
        
        # '='
        self.write_current_token()
        self.tokenizer.advance()
        
        # <expression>
        self.compileExpression()
        
        # ';'
        self.write_current_token()
        self.tokenizer.advance()

        self.write_close_tag("letStatement")

    def compileIf(self):
        """
        <ifStatement> ::= 'if' '(' <expression> ')' '{' <statements> '}' [ 'else' '{' <statements> '}' ]
        """
        self.write_open_tag("ifStatement")

        # 'if'
        self.write_current_token()
        self.tokenizer.advance()
        
        # '('
        self.write_current_token()
        self.tokenizer.advance()
        
        # <expression>
        self.compileExpression()
        
        # ')'
        self.write_current_token()
        self.tokenizer.advance()
        
        # '{'
        self.write_current_token()
        self.tokenizer.advance()
        
        # <statements>
        self.compileStatements()
        
        # '}'
        self.write_current_token()
        self.tokenizer.advance()
        
        # [ 'else' '{' <statements> '}' ]
        if (self.tokenizer.tokenType() == "KEYWORD" and
            self.tokenizer.keyword() == "else"):
            self.write_current_token()
            self.tokenizer.advance()  # 'else'
            self.write_current_token()
            self.tokenizer.advance()  # '{'
            self.compileStatements()
            self.write_current_token()
            self.tokenizer.advance()  # '}'

        self.write_close_tag("ifStatement")

    def compileWhile(self):
        """
        <whileStatement> ::= 'while' '(' <expression> ')' '{' <statements> '}'
        """
        self.write_open_tag("whileStatement")

        # 'while'
        self.write_current_token()
        self.tokenizer.advance()
        
        # '('
        self.write_current_token()
        self.tokenizer.advance()
        
        # <expression>
        self.compileExpression()
        
        # ')'
        self.write_current_token()
        self.tokenizer.advance()
        
        # '{'
        self.write_current_token()
        self.tokenizer.advance()
        
        # <statements>
        self.compileStatements()
        
        # '}'
        self.write_current_token()
        self.tokenizer.advance()

        self.write_close_tag("whileStatement")

    def compileStatements(self):
        """
        <statements> ::= { <statement> }
        """
        self.write_open_tag("statements")

        while (self.tokenizer.tokenType() == "KEYWORD" and
               self.tokenizer.keyword() in ["let", "if", "while"]):
            keyword = self.tokenizer.keyword()
            if keyword == "let":
                self.compileLet()
            elif keyword == "if":
                self.compileIf()
            elif keyword == "while":
                self.compileWhile()

        self.write_close_tag("statements")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_step6_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".xml")

    engine = CompilationEngineStep6(input_path, output_path)
    print(f"出力しました: {output_path}")

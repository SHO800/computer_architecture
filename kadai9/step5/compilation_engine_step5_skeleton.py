"""
Step5: 式の構文解析
compileExpressionとcompileTermを実装する
"""

import sys
from step4.compilation_engine_step4_answer import CompilationEngine


class CompilationEngineStep5(CompilationEngine):
    def compileExpression(self):
        """
        <expression> ::= <term> { ( '+' | '-' | '*' | '/' | '&' | '|' | '<' | '>' | '=' ) <term> }
        """
        self.write_open_tag("expression")

        # TODO:
        # 1. <term> を処理
        #    ヒント: self.compileTerm()
        
        # 2. { ( '+' | '-' | '*' | '/' | '&' | '|' | '<' | '>' | '=' ) <term> } を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "SYMBOL" and
        #              self.tokenizer.symbol() in ['+', '-', '*', '/', '&', '|', '<', '>', '=']):
        #           self.write_current_token()  # 演算子を出力
        #           self.tokenizer.advance()
        #           self.compileTerm()  # 次の<term>を処理

        self.write_close_tag("expression")

    def compileTerm(self):
        """
        <term> ::= <integerConstant> | <stringConstant> | <keywordConstant> | <varName> | <varName> '[' <expression> ']' | <subroutineCall> | '(' <expression> ')' | ( '-' | '~' ) <term>
        """
        self.write_open_tag("term")

        ttype = self.tokenizer.tokenType()

        # TODO:
        # 1. INT_CONST の場合
        #    ヒント:
        #       if ttype == "INT_CONST":
        #           self.write_current_token()
        #           self.tokenizer.advance()
        
        # 2. STRING_CONST の場合
        #    ヒント:
        #       elif ttype == "STRING_CONST":
        #           self.write_current_token()
        #           self.tokenizer.advance()
        
        # 3. KEYWORD の場合（true, false, null, this）
        #    ヒント:
        #       elif ttype == "KEYWORD":
        #           self.write_current_token()
        #           self.tokenizer.advance()
        
        # 4. IDENTIFIER の場合
        #    ヒント:
        #       elif ttype == "IDENTIFIER":
        #           self.write_current_token()  # 識別子を出力
        #           self.tokenizer.advance()
        #           # 次のトークンを確認
        #           if (self.tokenizer.tokenType() == "SYMBOL"):
        #               sym = self.tokenizer.symbol()
        #               if sym == '[':
        #                   # 配列アクセス
        #                   self.write_current_token()  # '['
        #                   self.tokenizer.advance()
        #                   self.compileExpression()
        #                   self.write_current_token()  # ']'
        #                   self.tokenizer.advance()
        #               elif sym == '.' or sym == '(':
        #                   # メソッド/関数呼び出し（Step7で実装）
        #                   self.compileSubroutineCall()  # Step7で実装
        #               # それ以外は変数（何もしない）
        
        # 5. SYMBOL が '(' の場合（括弧付き式）
        #    ヒント:
        #       elif ttype == "SYMBOL" and self.tokenizer.symbol() == '(':
        #           self.write_current_token()  # '('
        #           self.tokenizer.advance()
        #           self.compileExpression()
        #           self.write_current_token()  # ')'
        #           self.tokenizer.advance()
        
        # 6. SYMBOL が '-' または '~' の場合（単項演算子）
        #    ヒント:
        #       elif ttype == "SYMBOL" and self.tokenizer.symbol() in ['-', '~']:
        #           self.write_current_token()  # 演算子を出力
        #           self.tokenizer.advance()
        #           self.compileTerm()  # 次の<term>を処理

        self.write_close_tag("term")

    def compileExpressionList(self):
        """
        <expressionList> ::= ( <expression> { ',' <expression> } )?
        """
        self.write_open_tag("expressionList")

        # TODO:
        # 1. 次のトークンが ')' でなければ <expression> がある
        #    ヒント:
        #       if (self.tokenizer.tokenType() != "SYMBOL" or
        #           self.tokenizer.symbol() != ')'):
        #           # 式がある
        
        # 2. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 3. { ',' <expression> } を処理（',' がある限り繰り返し）
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "SYMBOL" and
        #              self.tokenizer.symbol() == ','):
        #           self.write_current_token()  # ','
        #           self.tokenizer.advance()
        #           self.compileExpression()

        self.write_close_tag("expressionList")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_step5_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".xml")

    engine = CompilationEngineStep5(input_path, output_path)
    print(f"出力しました: {output_path}")


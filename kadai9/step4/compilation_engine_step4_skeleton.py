"""
Step4: 構文解析の基本（CompilationEngine）
クラスとサブルーチンの構文解析を実装する
"""

import sys
from step3.jack_tokenizer_step3_answer import JackTokenizerStep3


class CompilationEngine:
    def __init__(self, input_path: str, output_path: str):
        """
        CompilationEngineを初期化する
        
        Args:
            input_path: 入力Jackファイルのパス
            output_path: 出力XMLファイルのパス
        """
        self.tokenizer = JackTokenizerStep3(input_path)
        self.out = open(output_path, "w", encoding="utf-8")
        self.indent_level = 0

        # TODO: 最初のトークンへ進む
        if self.tokenizer.hasMoreTokens():
            self.tokenizer.advance()

        # TODO: いきなりクラスから開始
        self.compileClass()
        self.out.close()

    def write_line(self, text: str):
        """インデント付きで1行XMLを書く"""
        self.out.write("  " * self.indent_level + text + "\n")

    def write_open_tag(self, tag: str):
        """開始タグを書く"""
        self.write_line(f"<{tag}>")
        self.indent_level += 1

    def write_close_tag(self, tag: str):
        """終了タグを書く"""
        self.indent_level -= 1
        self.write_line(f"</{tag}>")

    def write_current_token(self):
        """現在のトークンをXML形式で出力"""
        # TODO: tokenType() に応じて適切なXMLタグを出力
        # ttype = self.tokenizer.tokenType()
        # if ttype == "KEYWORD":
        #     val = self.tokenizer.keyword()
        #     self.write_line(f"<keyword> {val} </keyword>")
        # elif ttype == "SYMBOL":
        #     val = self.tokenizer.symbol()
        #     # XMLエスケープが必要: & → &amp;, < → &lt;, > → &gt;
        #     val = val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        #     self.write_line(f"<symbol> {val} </symbol>")
        # elif ttype == "IDENTIFIER":
        #     val = self.tokenizer.identifier()
        #     self.write_line(f"<identifier> {val} </identifier>")
        # elif ttype == "INT_CONST":
        #     val = self.tokenizer.intVal()
        #     self.write_line(f"<integerConstant> {val} </integerConstant>")
        # elif ttype == "STRING_CONST":
        #     val = self.tokenizer.stringVal()
        #     self.write_line(f"<stringConstant> {val} </stringConstant>")
        pass

    def compileClass(self):
        """
        <class> ::= 'class' <className> '{' <classVarDec>* <subroutineDec>* '}'
        """
        self.write_open_tag("class")

        # TODO: 1. 'class' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 2. <className> を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 3. '{' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 4. <classVarDec>* を処理（static または field で始まる限り繰り返し）
        # while (self.tokenizer.tokenType() == "KEYWORD" and
        #        self.tokenizer.keyword() in ["static", "field"]):
        #     self.compileClassVarDec()

        # TODO: 5. <subroutineDec>* を処理（constructor, function, method で始まる限り繰り返し）
        # while (self.tokenizer.tokenType() == "KEYWORD" and
        #        self.tokenizer.keyword() in ["constructor", "function", "method"]):
        #     self.compileSubroutine()

        # TODO: 6. '}' を処理
        # self.write_current_token()
        # if self.tokenizer.hasMoreTokens():
        #     self.tokenizer.advance()

        self.write_close_tag("class")

    def compileSubroutine(self):
        """
        <subroutineDec> ::= ('constructor' | 'function' | 'method') <returnType> <subroutineName> '(' <parameterList> ')' <subroutineBody>
        """
        self.write_open_tag("subroutineDec")

        # TODO: 1. ('constructor' | 'function' | 'method') を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 2. <returnType> を処理（KEYWORD または IDENTIFIER）
        # self.compileType()

        # TODO: 3. <subroutineName> を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 4. '(' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 5. <parameterList> を処理
        # self.compileParameterList()

        # TODO: 6. ')' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 7. <subroutineBody> を処理
        # self.compileSubroutineBody()

        self.write_close_tag("subroutineDec")

    def compileSubroutineBody(self):
        """
        <subroutineBody> ::= '{' <varDec>* <statements> '}'
        """
        self.write_open_tag("subroutineBody")

        # TODO: 1. '{' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 2. <varDec>* を処理（var で始まる限り繰り返し）
        # while (self.tokenizer.tokenType() == "KEYWORD" and
        #        self.tokenizer.keyword() == "var"):
        #     self.compileVarDec()

        # TODO: 3. <statements> を処理
        # self.compileStatements()

        # TODO: 4. '}' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        self.write_close_tag("subroutineBody")

    def compileClassVarDec(self):
        """
        <classVarDec> ::= ('static' | 'field') <type> <varName> { ',' <varName> } ';'
        """
        self.write_open_tag("classVarDec")

        # TODO: 1. ('static' | 'field') を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 2. <type> を処理
        # self.compileType()

        # TODO: 3. <varName> を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 4. { ',' <varName> } を処理（',' がある限り繰り返し）
        # while self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ',':
        #     self.write_current_token()
        #     self.tokenizer.advance()
        #     self.write_current_token()
        #     self.tokenizer.advance()

        # TODO: 5. ';' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        self.write_close_tag("classVarDec")

    def compileType(self):
        """
        <type> ::= 'int' | 'char' | 'boolean' | <className>
        """
        # TODO: <type> を処理（KEYWORD または IDENTIFIER）
        # self.write_current_token()
        # self.tokenizer.advance()
        pass

    def compileParameterList(self):
        """
        <parameterList> ::= ( ( <type> <varName> ) { ',' <type> <varName> } )?
        """
        self.write_open_tag("parameterList")

        # TODO: 1. 次のトークンが ')' でなければパラメータがある
        # if self.tokenizer.tokenType() != "SYMBOL" or self.tokenizer.symbol() != ')':
        #     # <type>
        #     self.compileType()
        #     # <varName>
        #     self.write_current_token()
        #     self.tokenizer.advance()
        #     
        #     # TODO: 2. { ',' <type> <varName> } を処理（',' がある限り繰り返し）
        #     # while self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ',':
        #     #     self.write_current_token()
        #     #     self.tokenizer.advance()
        #     #     self.compileType()
        #     #     self.write_current_token()
        #     #     self.tokenizer.advance()

        self.write_close_tag("parameterList")

    def compileVarDec(self):
        """
        <varDec> ::= 'var' <type> <varName> { ',' <varName> } ';'
        """
        self.write_open_tag("varDec")

        # TODO: 1. 'var' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 2. <type> を処理
        # self.compileType()

        # TODO: 3. <varName> を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        # TODO: 4. { ',' <varName> } を処理（',' がある限り繰り返し）
        # while self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ',':
        #     self.write_current_token()
        #     self.tokenizer.advance()
        #     self.write_current_token()
        #     self.tokenizer.advance()

        # TODO: 5. ';' を処理
        # self.write_current_token()
        # self.tokenizer.advance()

        self.write_close_tag("varDec")

    def compileStatements(self):
        """
        <statements> ::= { <statement> }
        """
        self.write_open_tag("statements")
        # Step4ではstatementsは空（Step6, Step7で実装）
        self.write_close_tag("statements")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_step4_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".xml")

    engine = CompilationEngine(input_path, output_path)
    print(f"出力しました: {output_path}")

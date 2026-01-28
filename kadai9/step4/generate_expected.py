"""
Step4の正解ファイルを生成するスクリプト
"""

import sys
from pathlib import Path

# step1, step2, step3のモジュールをインポートできるようにパスを追加
step1_dir = Path(__file__).parent.parent / "step1"
step2_dir = Path(__file__).parent.parent / "step2"
step3_dir = Path(__file__).parent.parent / "step3"
sys.path.insert(0, str(step1_dir))
sys.path.insert(0, str(step2_dir))
sys.path.insert(0, str(step3_dir))

# step1のモジュールを直接インポート
from jack_tokenizer_answer import KEYWORDS, SYMBOLS, JackTokenizer, write_tokens_xml
import re

# step2のクラスを再定義
class JackTokenizerStep2(JackTokenizer):
    def _remove_comments(self, text: str) -> str:
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        text = re.sub(r"//.*", "", text)
        return text

    def _tokenize(self, text: str):
        text = self._remove_comments(text)
        return super()._tokenize(text)

# step3のクラスを再定義
class JackTokenizerStep3(JackTokenizerStep2):
    def _tokenize(self, text: str):
        text = self._remove_comments(text)
        tokens = []
        i = 0
        n = len(text)

        while i < n:
            c = text[i]
            if c.isspace():
                i += 1
                continue
            if c == '"':
                j = i + 1
                while j < n and text[j] != '"':
                    if text[j] == '\\' and j + 1 < n:
                        j += 2
                    else:
                        j += 1
                if j >= n:
                    raise ValueError("Unterminated string constant")
                val = text[i+1:j]
                val = val.replace('\\"', '"').replace('\\\\', '\\')
                tokens.append(("STRING_CONST", val))
                i = j + 1
                continue
            if c in SYMBOLS:
                tokens.append(("SYMBOL", c))
                i += 1
                continue
            if c.isdigit():
                j = i
                while j < n and text[j].isdigit():
                    j += 1
                val = int(text[i:j])
                tokens.append(("INT_CONST", val))
                i = j
                continue
            if c.isalpha() or c == "_":
                j = i
                while j < n and (text[j].isalnum() or text[j] == "_"):
                    j += 1
                word = text[i:j]
                if word in KEYWORDS:
                    tokens.append(("KEYWORD", word))
                else:
                    tokens.append(("IDENTIFIER", word))
                i = j
                continue
            raise ValueError(f"Unexpected character {c!r} at position {i}")

        return tokens

class CompilationEngine:
    def __init__(self, input_path: str, output_path: str):
        self.tokenizer = JackTokenizerStep3(input_path)
        self.out = open(output_path, "w", encoding="utf-8")
        self.indent_level = 0

        if self.tokenizer.hasMoreTokens():
            self.tokenizer.advance()

        self.compileClass()
        self.out.close()

    def write_line(self, text: str):
        self.out.write("  " * self.indent_level + text + "\n")

    def write_open_tag(self, tag: str):
        self.write_line(f"<{tag}>")
        self.indent_level += 1

    def write_close_tag(self, tag: str):
        self.indent_level -= 1
        self.write_line(f"</{tag}>")

    def write_current_token(self):
        ttype = self.tokenizer.tokenType()
        if ttype == "KEYWORD":
            val = self.tokenizer.keyword()
            self.write_line(f"<keyword> {val} </keyword>")
        elif ttype == "SYMBOL":
            val = self.tokenizer.symbol()
            val = val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            self.write_line(f"<symbol> {val} </symbol>")
        elif ttype == "IDENTIFIER":
            val = self.tokenizer.identifier()
            self.write_line(f"<identifier> {val} </identifier>")
        elif ttype == "INT_CONST":
            val = self.tokenizer.intVal()
            self.write_line(f"<integerConstant> {val} </integerConstant>")
        elif ttype == "STRING_CONST":
            val = self.tokenizer.stringVal()
            self.write_line(f"<stringConstant> {val} </stringConstant>")

    def compileClass(self):
        """<class> ::= 'class' <className> '{' <classVarDec>* <subroutineDec>* '}'"""
        self.write_open_tag("class")

        # 'class'
        self.write_current_token()
        self.tokenizer.advance()

        # <className>
        self.write_current_token()
        self.tokenizer.advance()

        # '{'
        self.write_current_token()
        self.tokenizer.advance()

        # <classVarDec>*
        while (self.tokenizer.tokenType() == "KEYWORD" and 
               self.tokenizer.keyword() in ["static", "field"]):
            self.compileClassVarDec()

        # <subroutineDec>*
        while (self.tokenizer.tokenType() == "KEYWORD" and 
               self.tokenizer.keyword() in ["constructor", "function", "method"]):
            self.compileSubroutine()

        # '}'
        self.write_current_token()
        if self.tokenizer.hasMoreTokens():
            self.tokenizer.advance()

        self.write_close_tag("class")

    def compileClassVarDec(self):
        """<classVarDec> ::= ('static' | 'field') <type> <varName> { ',' <varName> } ';'"""
        self.write_open_tag("classVarDec")

        # ('static' | 'field')
        self.write_current_token()
        self.tokenizer.advance()

        # <type>
        self.write_current_token()
        self.tokenizer.advance()

        # <varName>
        self.write_current_token()
        self.tokenizer.advance()

        # { ',' <varName> }
        while (self.tokenizer.tokenType() == "SYMBOL" and 
               self.tokenizer.symbol() == ','):
            self.write_current_token()
            self.tokenizer.advance()
            self.write_current_token()
            self.tokenizer.advance()

        # ';'
        self.write_current_token()
        self.tokenizer.advance()

        self.write_close_tag("classVarDec")

    def compileSubroutine(self):
        """<subroutineDec> ::= ('constructor' | 'function' | 'method') <returnType> <subroutineName> '(' <parameterList> ')' <subroutineBody>"""
        self.write_open_tag("subroutineDec")

        # ('constructor' | 'function' | 'method')
        self.write_current_token()
        self.tokenizer.advance()

        # <returnType>
        self.write_current_token()
        self.tokenizer.advance()

        # <subroutineName>
        self.write_current_token()
        self.tokenizer.advance()

        # '('
        self.write_current_token()
        self.tokenizer.advance()

        # <parameterList>
        self.compileParameterList()

        # ')'
        self.write_current_token()
        self.tokenizer.advance()

        # <subroutineBody>
        self.compileSubroutineBody()

        self.write_close_tag("subroutineDec")

    def compileParameterList(self):
        """<parameterList> ::= ( ( <type> <varName> ) { ',' <type> <varName> } )?"""
        self.write_open_tag("parameterList")

        if (self.tokenizer.tokenType() != "SYMBOL" or 
            self.tokenizer.symbol() != ')'):
            # <type>
            self.write_current_token()
            self.tokenizer.advance()

            # <varName>
            self.write_current_token()
            self.tokenizer.advance()

            # { ',' <type> <varName> }
            while (self.tokenizer.tokenType() == "SYMBOL" and 
                   self.tokenizer.symbol() == ','):
                self.write_current_token()
                self.tokenizer.advance()
                self.write_current_token()
                self.tokenizer.advance()
                self.write_current_token()
                self.tokenizer.advance()

        self.write_close_tag("parameterList")

    def compileSubroutineBody(self):
        """<subroutineBody> ::= '{' <varDec>* <statements> '}'"""
        self.write_open_tag("subroutineBody")

        # '{'
        self.write_current_token()
        self.tokenizer.advance()

        # <varDec>*
        while (self.tokenizer.tokenType() == "KEYWORD" and 
               self.tokenizer.keyword() == "var"):
            self.compileVarDec()

        # <statements>
        self.compileStatements()

        # '}'
        self.write_current_token()
        self.tokenizer.advance()

        self.write_close_tag("subroutineBody")

    def compileVarDec(self):
        """<varDec> ::= 'var' <type> <varName> { ',' <varName> } ';'"""
        self.write_open_tag("varDec")

        # 'var'
        self.write_current_token()
        self.tokenizer.advance()

        # <type>
        self.write_current_token()
        self.tokenizer.advance()

        # <varName>
        self.write_current_token()
        self.tokenizer.advance()

        # { ',' <varName> }
        while (self.tokenizer.tokenType() == "SYMBOL" and 
               self.tokenizer.symbol() == ','):
            self.write_current_token()
            self.tokenizer.advance()
            self.write_current_token()
            self.tokenizer.advance()

        # ';'
        self.write_current_token()
        self.tokenizer.advance()

        self.write_close_tag("varDec")

    def compileStatements(self):
        """<statements> ::= { <statement> }"""
        self.write_open_tag("statements")
        self.write_close_tag("statements")

if __name__ == "__main__":
    step_dir = Path(__file__).parent
    input_path = step_dir / "test.jack"
    output_path = step_dir / "test.xml"
    expected_path = step_dir / "test.xml.expected"
    
    engine = CompilationEngine(str(input_path), str(output_path))
    
    # test.xmlをtest.xml.expectedにコピー
    import shutil
    shutil.copy(output_path, expected_path)
    print(f"生成しました: {expected_path}")

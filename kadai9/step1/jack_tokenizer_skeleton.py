"""
Step1: JackTokenizerの基本実装
字句解析器の骨格を作成し、基本的なトークン分割を実装する
"""

KEYWORDS = {
    "class", "constructor", "function", "method", "field", "static", "var",
    "int", "char", "boolean", "void", "true", "false", "null", "this",
    "let", "do", "if", "else", "while", "return"
}

SYMBOLS = set("{}()[].,;+-*/&|<>=~")


class JackTokenizer:
    def __init__(self, input_path: str):
        """
        JackTokenizerを初期化する
        
        Args:
            input_path: 入力Jackファイルのパス
        """
        # TODO: ファイルを読み込んで self.source に保存
        # with open(input_path, "r", encoding="utf-8") as f:
        #     self.source = f.read()
        
        # TODO: self._tokenize() を呼び出してトークン列を生成
        # self.tokens = self._tokenize(self.source)
        
        # TODO: self.index と self.current を初期化
        # self.index = -1
        # self.current = None
        pass

    def _tokenize(self, text: str):
        """
        ソースコード文字列をトークン列に分割する
        
        Args:
            text: ソースコード文字列
            
        Returns:
            トークン列のリスト [(token_type, value), ...]
        """
        tokens = []
        i = 0  # 現在の位置
        n = len(text)  # 文字列の長さ
        
        while i < n:
            c = text[i]  # 現在の文字
            
            # TODO: 1. 空白をスキップ
            # if c.isspace():
            #     i += 1
            #     continue
            
            # TODO: 2. 記号を1文字トークンとして認識
            # if c in SYMBOLS:
            #     tokens.append(("SYMBOL", c))
            #     i += 1
            #     continue
            
            # TODO: 3. 数字の連続を INT_CONST として認識
            # if c.isdigit():
            #     j = i
            #     while j < n and text[j].isdigit():
            #         j += 1
            #     val = int(text[i:j])
            #     tokens.append(("INT_CONST", val))
            #     i = j
            #     continue
            
            # TODO: 4. 英字または '_' から始まる連続を KEYWORD または IDENTIFIER として認識
            # if c.isalpha() or c == "_":
            #     j = i
            #     while j < n and (text[j].isalnum() or text[j] == "_"):
            #         j += 1
            #     word = text[i:j]
            #     if word in KEYWORDS:
            #         tokens.append(("KEYWORD", word))
            #     else:
            #         tokens.append(("IDENTIFIER", word))
            #     i = j
            #     continue
            
            # ここに来たら不正な文字
            raise ValueError(f"Unexpected character {c!r} at position {i}")
        
        return tokens

    def hasMoreTokens(self) -> bool:
        """
        まだトークンが残っているかどうかを返す
        
        Returns:
            True: まだトークンが残っている
            False: トークンがなくなった
        """
        # TODO: self.index と self.tokens の長さから判定
        # return self.index + 1 < len(self.tokens)
        pass

    def advance(self):
        """
        次のトークンに進む
        """
        # TODO: self.index を1つ進めて self.current を更新
        # if not self.hasMoreTokens():
        #     raise StopIteration("No more tokens")
        # self.index += 1
        # self.current = self.tokens[self.index]
        pass

    def tokenType(self) -> str:
        """
        現在のトークンの種類を返す
        
        Returns:
            "KEYWORD", "SYMBOL", "IDENTIFIER", "INT_CONST", "STRING_CONST" のいずれか
        """
        # TODO: self.current[0] を返す（エラーチェックも含む）
        # if self.current is None:
        #     raise RuntimeError("No current token, call advance() first")
        # return self.current[0]
        pass

    def keyword(self) -> str:
        """
        現在のトークンがKEYWORDの場合、その値を返す
        
        Returns:
            キーワードの文字列
        """
        # TODO: トークンタイプがKEYWORDであることを確認して、値を返す
        # ttype, val = self.current
        # if ttype != "KEYWORD":
        #     raise RuntimeError("Current token is not a keyword")
        # return val
        pass

    def symbol(self) -> str:
        """
        現在のトークンがSYMBOLの場合、その値を返す
        
        Returns:
            記号の文字列
        """
        # TODO: トークンタイプがSYMBOLであることを確認して、値を返す
        # ttype, val = self.current
        # if ttype != "SYMBOL":
        #     raise RuntimeError("Current token is not a symbol")
        # return val
        pass

    def identifier(self) -> str:
        """
        現在のトークンがIDENTIFIERの場合、その値を返す
        
        Returns:
            識別子の文字列
        """
        # TODO: トークンタイプがIDENTIFIERであることを確認して、値を返す
        # ttype, val = self.current
        # if ttype != "IDENTIFIER":
        #     raise RuntimeError("Current token is not an identifier")
        # return val
        pass

    def intVal(self) -> int:
        """
        現在のトークンがINT_CONSTの場合、その値を返す
        
        Returns:
            整数値
        """
        # TODO: トークンタイプがINT_CONSTであることを確認して、値を返す
        # ttype, val = self.current
        # if ttype != "INT_CONST":
        #     raise RuntimeError("Current token is not an int constant")
        # return val
        pass

    def stringVal(self) -> str:
        """
        現在のトークンがSTRING_CONSTの場合、その値を返す
        
        Returns:
            文字列値
        """
        # TODO: トークンタイプがSTRING_CONSTであることを確認して、値を返す
        # ttype, val = self.current
        # if ttype != "STRING_CONST":
        #     raise RuntimeError("Current token is not a string constant")
        # return val
        pass


def write_tokens_xml(tokenizer: JackTokenizer, output_path: str):
    """
    JackTokenizerを使ってtokens.xmlを出力する
    
    Args:
        tokenizer: JackTokenizerインスタンス
        output_path: 出力ファイルのパス
    """
    def escape(s: str) -> str:
        """
        XML用にエスケープする
        
        Args:
            s: エスケープする文字列
            
        Returns:
            エスケープされた文字列
        """
        # TODO: &, <, > を XML 用にエスケープ
        # return (
        #     s.replace("&", "&amp;")
        #      .replace("<", "&lt;")
        #      .replace(">", "&gt;")
        # )
        pass

    # TODO: ファイルを開いてXMLを出力
    # with open(output_path, "w", encoding="utf-8") as out:
    #     out.write("<tokens>\n")
    #     while tokenizer.hasMoreTokens():
    #         tokenizer.advance()
    #         ttype = tokenizer.tokenType()
    #         if ttype == "KEYWORD":
    #             val = tokenizer.keyword()
    #             out.write(f"<keyword> {val} </keyword>\n")
    #         elif ttype == "SYMBOL":
    #             val = escape(tokenizer.symbol())
    #             out.write(f"<symbol> {val} </symbol>\n")
    #         elif ttype == "IDENTIFIER":
    #             val = tokenizer.identifier()
    #             out.write(f"<identifier> {val} </identifier>\n")
    #         elif ttype == "INT_CONST":
    #             val = tokenizer.intVal()
    #             out.write(f"<integerConstant> {val} </integerConstant>\n")
    #         elif ttype == "STRING_CONST":
    #             val = tokenizer.stringVal()
    #             out.write(f"<stringConstant> {val} </stringConstant>\n")
    #     out.write("</tokens>\n")
    pass


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python jack_tokenizer_skeleton.py Prog.jack")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", "T.xml")
    
    tokenizer = JackTokenizer(input_path)
    write_tokens_xml(tokenizer, output_path)
    print(f"出力しました: {output_path}")

"""
Step9: 式とlet文のコード生成
構文解析の結果からVMコードを生成する（式とlet文のみ）
"""

import sys
from pathlib import Path

# モジュールパスの設定（親ディレクトリを追加）
script_dir = Path(__file__).parent
parent_dir = script_dir.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

from step3.jack_tokenizer_step3_skeleton import JackTokenizerStep3
from step8.vm_writer_skeleton import VMWriter
from step8.symbol_table_skeleton import SymbolTable


class CompilationEngineVMStep9:
    def __init__(self, input_path: str, output_path: str):
        """
        CompilationEngineVMを初期化する
        
        Args:
            input_path: 入力Jackファイルのパス
            output_path: 出力VMファイルのパス
        """
        self.tokenizer = JackTokenizerStep3(input_path)
        self.vm_writer = VMWriter(output_path)
        self.symbol_table = SymbolTable()
        self.current_class_name = None
        self.current_subroutine_name = None
        self.current_subroutine_kind = None
        self.label_counter = 0

        if self.tokenizer.hasMoreTokens():
            self.tokenizer.advance()

        self.compileClass()
        self.vm_writer.close()

    def _kindToSegment(self, kind: str) -> str:
        """変数の種類をVMセグメントに変換"""
        if kind == "static":
            return "static"
        elif kind == "field":
            return "this"
        elif kind == "arg":
            return "argument"
        elif kind == "var":
            return "local"
        raise ValueError(f"Unknown kind: {kind}")

    def _getType(self) -> str:
        """型を取得（KEYWORD または IDENTIFIER）"""
        ttype = self.tokenizer.tokenType()
        if ttype == "KEYWORD":
            return self.tokenizer.keyword()
        elif ttype == "IDENTIFIER":
            return self.tokenizer.identifier()
        raise ValueError(f"Expected type (KEYWORD or IDENTIFIER), got {ttype}")

    def compileClass(self):
        """<class> ::= 'class' <className> '{' <classVarDec>* <subroutineDec>* '}'"""
        if self.tokenizer.tokenType() == "KEYWORD" and self.tokenizer.keyword() == "class":
            self.tokenizer.advance()
        else:
            raise ValueError(f"Expected 'class', got {self.tokenizer.tokenType()}")
        if self.tokenizer.tokenType() != "IDENTIFIER":
            raise ValueError(f"Expected identifier for class name, got {self.tokenizer.tokenType()}")
        self.current_class_name = self.tokenizer.identifier()
        self.tokenizer.advance()
        self.tokenizer.advance()  # '{'
        while (self.tokenizer.tokenType() == "KEYWORD" and
               self.tokenizer.keyword() in ["static", "field"]):
            self.compileClassVarDec()
        while (self.tokenizer.tokenType() == "KEYWORD" and
               self.tokenizer.keyword() in ["constructor", "function", "method"]):
            self.compileSubroutine()
        if self.tokenizer.hasMoreTokens():
            self.tokenizer.advance()  # '}'

    def compileClassVarDec(self):
        """<classVarDec> ::= ('static' | 'field') <type> <varName> { ',' <varName> } ';'"""
        kind = self.tokenizer.keyword()
        self.tokenizer.advance()
        var_type = self._getType()
        self.tokenizer.advance()
        name = self.tokenizer.identifier()
        self.symbol_table.define(name, var_type, kind)
        self.tokenizer.advance()
        while (self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ','):
            self.tokenizer.advance()
            name = self.tokenizer.identifier()
            self.symbol_table.define(name, var_type, kind)
            self.tokenizer.advance()
        self.tokenizer.advance()  # ';'

    def compileSubroutine(self):
        """<subroutineDec> ::= ... """
        self.symbol_table.startSubroutine()
        self.current_subroutine_kind = self.tokenizer.keyword()
        self.tokenizer.advance()
        # TODO(Step12): method の場合は this を引数0として定義する
        # if self.current_subroutine_kind == "method":
        #     self.symbol_table.define("this", self.current_class_name, "arg")
        self._getType()
        self.tokenizer.advance()
        self.current_subroutine_name = self.tokenizer.identifier()
        self.tokenizer.advance()
        self.tokenizer.advance()  # '('
        self.compileParameterList()
        self.tokenizer.advance()  # ')'
        self.compileSubroutineBody()

    def compileParameterList(self):
        """<parameterList> ::= ( ( <type> <varName> ) { ',' <type> <varName> } )?"""
        if self.tokenizer.tokenType() != "SYMBOL" or self.tokenizer.symbol() != ')':
            var_type = self._getType()
            self.tokenizer.advance()
            name = self.tokenizer.identifier()
            self.symbol_table.define(name, var_type, "arg")
            self.tokenizer.advance()
            while (self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ','):
                self.tokenizer.advance()
                var_type = self._getType()
                self.tokenizer.advance()
                name = self.tokenizer.identifier()
                self.symbol_table.define(name, var_type, "arg")
                self.tokenizer.advance()

    def compileSubroutineBody(self):
        """<subroutineBody> ::= '{' <varDec>* <statements> '}'"""
        self.tokenizer.advance()  # '{'
        n_locals = 0
        while (self.tokenizer.tokenType() == "KEYWORD" and self.tokenizer.keyword() == "var"):
            n_locals += self.compileVarDec()
        full_name = f"{self.current_class_name}.{self.current_subroutine_name}"
        self.vm_writer.writeFunction(full_name, n_locals)
        # TODO(Step12): constructor / method の場合に this を正しく設定する
        # - constructor: Memory.alloc を呼んで pointer 0 に設定
        # - method: argument 0 を pointer 0 に設定
        self.compileStatements()
        self.tokenizer.advance()  # '}'

    def compileVarDec(self):
        """<varDec> ::= 'var' <type> <varName> { ',' <varName> } ';'  → 定義した変数の数を返す"""
        self.tokenizer.advance()  # 'var'
        var_type = self._getType()
        self.tokenizer.advance()
        name = self.tokenizer.identifier()
        self.symbol_table.define(name, var_type, "var")
        count = 1
        self.tokenizer.advance()
        while (self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ','):
            self.tokenizer.advance()
            name = self.tokenizer.identifier()
            self.symbol_table.define(name, var_type, "var")
            count += 1
            self.tokenizer.advance()
        self.tokenizer.advance()  # ';'
        return count

    def compileStatements(self):
        """<statements> ::= { <statement> }"""
        while (self.tokenizer.tokenType() == "KEYWORD" and
               self.tokenizer.keyword() in ["let", "if", "while", "do", "return"]):
            keyword = self.tokenizer.keyword()
            if keyword == "let":
                self.compileLet()
            elif keyword == "if":
                self.compileIf()
            elif keyword == "while":
                self.compileWhile()
            elif keyword == "do":
                self.compileDo()
            elif keyword == "return":
                self.compileReturn()

    def compileLet(self):
        """<letStatement> ::= 'let' <varName> [ '[' <expression> ']' ] '=' <expression> ';'"""
        self.tokenizer.advance()  # 'let'
        var_name = self.tokenizer.identifier()
        self.tokenizer.advance()
        is_array = False
        if (self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == '['):
            is_array = True
            self.tokenizer.advance()
            self.compileExpression()
            self.tokenizer.advance()  # ']'
            kind = self.symbol_table.kindOf(var_name)
            index = self.symbol_table.indexOf(var_name)
            segment = self._kindToSegment(kind)
            self.vm_writer.writePush(segment, index)
            self.vm_writer.writeArithmetic("add")
        self.tokenizer.advance()  # '='
        self.compileExpression()
        self.tokenizer.advance()  # ';'
        if is_array:
            self.vm_writer.writePop("temp", 0)
            self.vm_writer.writePop("pointer", 1)
            self.vm_writer.writePush("temp", 0)
            self.vm_writer.writePop("that", 0)
        else:
            kind = self.symbol_table.kindOf(var_name)
            index = self.symbol_table.indexOf(var_name)
            segment = self._kindToSegment(kind)
            self.vm_writer.writePop(segment, index)

    def compileExpression(self):
        """<expression> ::= <term> { ( '+' | '-' | '*' | '/' | '&' | '|' | '<' | '>' | '=' ) <term> }"""
        self.compileTerm()
        ops = ['+', '-', '*', '/', '&', '|', '<', '>', '=']
        while (self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() in ops):
            op = self.tokenizer.symbol()
            self.tokenizer.advance()
            self.compileTerm()
            # TODO: op に応じて VM コードを1行ずつ出力する
            # 例:
            # - '+' → self.vm_writer.writeArithmetic("add")
            # - '*' → self.vm_writer.writeCall("Math.multiply", 2)
            if op == '+':
                self.vm_writer.writeArithmetic("add")
            elif op == '-':
                self.vm_writer.writeArithmetic("sub")
            elif op == '*':
                self.vm_writer.writeCall("Math.multiply", 2)
            elif op == '/':
                self.vm_writer.writeCall("Math.divide", 2)
            elif op == '&':
                self.vm_writer.writeArithmetic("and")
            elif op == '|':
                self.vm_writer.writeArithmetic("or")
            elif op == '<':
                self.vm_writer.writeArithmetic("lt")
            elif op == '>':
                self.vm_writer.writeArithmetic("gt")
            elif op == '=':
                self.vm_writer.writeArithmetic("eq")
            # raise NotImplementedError("TODO(Step9): 演算子に対応する VM 出力を実装してください")

    def compileTerm(self):
        """<term> ::= 整数/文字列/キーワード/変数/配列/括弧式/単項演算子"""
        ttype = self.tokenizer.tokenType()
        if ttype == "INT_CONST":
            val = self.tokenizer.intVal()
            self.vm_writer.writePush("constant", val)
            self.tokenizer.advance()
        elif ttype == "STRING_CONST":
            val = self.tokenizer.stringVal()
            self.vm_writer.writePush("constant", len(val))
            self.vm_writer.writeCall("String.new", 1)
            for c in val:
                self.vm_writer.writePush("constant", ord(c))
                self.vm_writer.writeCall("String.appendChar", 2)
            self.tokenizer.advance()
        elif ttype == "KEYWORD":
            keyword = self.tokenizer.keyword()
            if keyword == "true":
                self.vm_writer.writePush("constant", 0)
                self.vm_writer.writeArithmetic("not")
            elif keyword == "false" or keyword == "null":
                self.vm_writer.writePush("constant", 0)
            elif keyword == "this":
                self.vm_writer.writePush("pointer", 0)
            self.tokenizer.advance()
        elif ttype == "IDENTIFIER":
            name = self.tokenizer.identifier()
            self.tokenizer.advance()
            if self.tokenizer.tokenType() == "SYMBOL":
                sym = self.tokenizer.symbol()
                if sym == '[':
                    self.tokenizer.advance()
                    self.compileExpression()
                    self.tokenizer.advance()  # ']'
                    kind = self.symbol_table.kindOf(name)
                    index = self.symbol_table.indexOf(name)
                    segment = self._kindToSegment(kind)
                    self.vm_writer.writePush(segment, index)
                    self.vm_writer.writeArithmetic("add")
                    self.vm_writer.writePop("pointer", 1)
                    self.vm_writer.writePush("that", 0)
                elif sym == '.' or sym == '(':
                    # TODO(Step11): サブルーチン呼び出し（識別子は既に読み込まれている）
                    raise NotImplementedError("TODO(Step11): サブルーチン呼び出しを実装してください")
                else:
                    kind = self.symbol_table.kindOf(name)
                    index = self.symbol_table.indexOf(name)
                    segment = self._kindToSegment(kind)
                    self.vm_writer.writePush(segment, index)
            else:
                # 変数
                kind = self.symbol_table.kindOf(name)
                index = self.symbol_table.indexOf(name)
                segment = self._kindToSegment(kind)
                self.vm_writer.writePush(segment, index)
        elif ttype == "SYMBOL":
            sym = self.tokenizer.symbol()
            if sym == '(':
                self.tokenizer.advance()
                self.compileExpression()
                self.tokenizer.advance()  # ')'
            elif sym in ['-', '~']:
                self.tokenizer.advance()
                self.compileTerm()
                if sym == '-':
                    self.vm_writer.writeArithmetic("neg")
                elif sym == '~':
                    self.vm_writer.writeArithmetic("not")

    def compileIf(self):
        """Step10 で実装（if 文の VM コード生成）"""
        raise NotImplementedError("TODO(Step10): compileIf を実装してください")

    def compileWhile(self):
        """Step10 で実装（while 文の VM コード生成）"""
        raise NotImplementedError("TODO(Step10): compileWhile を実装してください")

    def compileDo(self):
        """Step11 で実装（do 文 / サブルーチン呼び出しの VM コード生成）"""
        raise NotImplementedError("TODO(Step11): compileDo を実装してください")

    def compileReturn(self):
        """return文（voidの場合は 0 を push）"""
        self.tokenizer.advance()  # 'return'
        if (self.tokenizer.tokenType() != "SYMBOL" or self.tokenizer.symbol() != ';'):
            self.compileExpression()
        else:
            self.vm_writer.writePush("constant", 0)
        self.tokenizer.advance()  # ';'
        self.vm_writer.writeReturn()

    def compileExpressionList(self):
        """<expressionList> ::= ( <expression> { ',' <expression> } )?  → 式の数を返す"""
        count = 0
        if self.tokenizer.tokenType() != "SYMBOL" or self.tokenizer.symbol() != ')':
            self.compileExpression()
            count = 1
            while (self.tokenizer.tokenType() == "SYMBOL" and self.tokenizer.symbol() == ','):
                self.tokenizer.advance()
                self.compileExpression()
                count += 1
        return count


if __name__ == "__main__":
    # 引数が無い場合は test.jack を使う（授業用の簡易実行）
    if len(sys.argv) != 2:
        sys.argv = [sys.argv[0], "test.jack"]

    input_path = sys.argv[1]

    # パスの解決
    input_path_obj = Path(input_path)
    if not input_path_obj.is_absolute():
        if input_path_obj.exists():
            input_path = str(input_path_obj.resolve())
        else:
            script_dir = Path(__file__).parent
            script_based_path = script_dir / input_path
            if script_based_path.exists():
                input_path = str(script_based_path.resolve())
            else:
                input_path = str(input_path_obj)

    output_path = input_path.replace(".jack", ".vm")

    engine = CompilationEngineVMStep9(input_path, output_path)
    print(f"出力しました: {output_path}")

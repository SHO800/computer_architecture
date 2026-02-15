"""
Step9: 式とlet文のコード生成
構文解析の結果からVMコードを生成する（式とlet文のみ）
"""

import sys
from step3.jack_tokenizer_step3_answer import JackTokenizerStep3
from step8.vm_writer_answer import VMWriter
from step8.symbol_table_answer import SymbolTable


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
        """
        変数の種類をVMセグメントに変換
        
        Args:
            kind: 変数の種類（static, field, arg, var）
            
        Returns:
            VMセグメント名
        """
        # TODO: kind に応じてセグメント名を返す
        # ヒント:
        #   if kind == "static":
        #       return "static"
        #   elif kind == "field":
        #       return "this"
        #   elif kind == "arg":
        #       return "argument"
        #   elif kind == "var":
        #       return "local"
        #   else:
        #       raise ValueError(f"Unknown kind: {kind}")
        pass

    def compileClass(self):
        """
        <class> ::= 'class' <className> '{' <classVarDec>* <subroutineDec>* '}'
        """
        # TODO:
        # 1. 'class' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. <className> を取得して self.current_class_name に保存
        #    ヒント:
        #       if self.tokenizer.tokenType() == "IDENTIFIER":
        #           self.current_class_name = self.tokenizer.identifier()
        #           self.tokenizer.advance()
        
        # 3. '{' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 4. <classVarDec>* を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "KEYWORD" and
        #              self.tokenizer.keyword() in ["static", "field"]):
        #           self.compileClassVarDec()
        
        # 5. <subroutineDec>* を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "KEYWORD" and
        #              self.tokenizer.keyword() in ["constructor", "function", "method"]):
        #           self.compileSubroutine()
        
        # 6. '}' をスキップ
        #    ヒント: self.tokenizer.advance()
        pass

    def compileClassVarDec(self):
        """
        <classVarDec> ::= ('static' | 'field') <type> <varName> { ',' <varName> } ';'
        """
        # TODO:
        # 1. ('static' | 'field') を取得して kind に保存
        #    ヒント:
        #       kind = self.tokenizer.keyword()  # "static" または "field"
        #       self.tokenizer.advance()
        
        # 2. <type> を取得
        #    ヒント:
        #       if self.tokenizer.tokenType() == "KEYWORD":
        #           var_type = self.tokenizer.keyword()  # "int", "char", "boolean"
        #       else:
        #           var_type = self.tokenizer.identifier()  # クラス名
        #       self.tokenizer.advance()
        
        # 3. <varName> を取得して SymbolTable に登録
        #    ヒント:
        #       name = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        #       self.symbol_table.define(name, var_type, kind)
        
        # 4. { ',' <varName> } を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "SYMBOL" and
        #              self.tokenizer.symbol() == ','):
        #           self.tokenizer.advance()  # ','
        #           name = self.tokenizer.identifier()
        #           self.tokenizer.advance()
        #           self.symbol_table.define(name, var_type, kind)
        
        # 5. ';' をスキップ
        #    ヒント: self.tokenizer.advance()
        pass

    def compileSubroutine(self):
        """
        <subroutineDec> ::= ('constructor' | 'function' | 'method') <returnType> <subroutineName> '(' <parameterList> ')' <subroutineBody>
        """
        # TODO:
        # 1. サブルーチンスコープを開始
        #    ヒント: self.symbol_table.startSubroutine()
        
        # 2. ('constructor' | 'function' | 'method') を取得
        #    ヒント:
        #       self.current_subroutine_kind = self.tokenizer.keyword()
        #       self.tokenizer.advance()
        
        # 3. メソッドの場合、thisを引数0として定義
        #    ヒント:
        #       if self.current_subroutine_kind == "method":
        #           self.symbol_table.define("this", self.current_class_name, "arg")
        
        # 4. <returnType> をスキップ（KEYWORD または IDENTIFIER）
        #    ヒント:
        #       if self.tokenizer.tokenType() == "KEYWORD":
        #           self.tokenizer.advance()
        #       else:
        #           self.tokenizer.advance()  # クラス名
        
        # 5. <subroutineName> を取得
        #    ヒント:
        #       self.current_subroutine_name = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        
        # 6. '(' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 7. <parameterList> を処理
        #    ヒント: self.compileParameterList()
        
        # 8. ')' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 9. <subroutineBody> を処理
        #    ヒント: self.compileSubroutineBody()
        pass

    def compileParameterList(self):
        """
        <parameterList> ::= ( ( <type> <varName> ) { ',' <type> <varName> } )?
        """
        # TODO:
        # 1. 次のトークンが ')' でなければパラメータがある
        #    ヒント:
        #       if (self.tokenizer.tokenType() == "SYMBOL" and
        #           self.tokenizer.symbol() == ')'):
        #           return  # パラメータなし
        
        # 2. <type> を取得
        #    ヒント:
        #       if self.tokenizer.tokenType() == "KEYWORD":
        #           param_type = self.tokenizer.keyword()
        #       else:
        #           param_type = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        
        # 3. <varName> を取得して SymbolTable に登録（kind="arg"）
        #    ヒント:
        #       name = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        #       self.symbol_table.define(name, param_type, "arg")
        
        # 4. { ',' <type> <varName> } を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "SYMBOL" and
        #              self.tokenizer.symbol() == ','):
        #           self.tokenizer.advance()  # ','
        #           # 2と3を繰り返す
        pass

    def compileSubroutineBody(self):
        """
        <subroutineBody> ::= '{' <varDec>* <statements> '}'
        """
        # TODO:
        # 1. '{' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. <varDec>* を処理（ローカル変数の数を数える）
        #    ヒント:
        #       n_locals = 0
        #       while (self.tokenizer.tokenType() == "KEYWORD" and
        #              self.tokenizer.keyword() == "var"):
        #           n_locals += self.compileVarDec()
        
        # 3. function コマンドを出力
        #    ヒント:
        #       full_name = f"{self.current_class_name}.{self.current_subroutine_name}"
        #       self.vm_writer.writeFunction(full_name, n_locals)
        
        # 4. <statements> を処理
        #    ヒント: self.compileStatements()
        
        # 5. '}' をスキップ
        #    ヒント: self.tokenizer.advance()
        pass

    def compileVarDec(self):
        """
        <varDec> ::= 'var' <type> <varName> { ',' <varName> } ';'
        
        Returns:
            定義されたローカル変数の数
        """
        # TODO:
        # 1. 'var' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. <type> を取得
        #    ヒント: compileClassVarDec()と同様
        
        # 3. <varName> を取得して SymbolTable に登録（kind="var"）
        #    ヒント:
        #       name = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        #       self.symbol_table.define(name, var_type, "var")
        #       count = 1
        
        # 4. { ',' <varName> } を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "SYMBOL" and
        #              self.tokenizer.symbol() == ','):
        #           self.tokenizer.advance()
        #           name = self.tokenizer.identifier()
        #           self.tokenizer.advance()
        #           self.symbol_table.define(name, var_type, "var")
        #           count += 1
        
        # 5. ';' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 6. 定義された変数の数を返す
        #    ヒント: return count
        pass

    def compileStatements(self):
        """
        <statements> ::= { <statement> }
        """
        # TODO:
        # let, if, while, do, return のいずれかで始まる限り繰り返し
        # ヒント:
        #   while (self.tokenizer.tokenType() == "KEYWORD" and
        #          self.tokenizer.keyword() in ["let", "if", "while", "do", "return"]):
        #       keyword = self.tokenizer.keyword()
        #       if keyword == "let":
        #           self.compileLet()
        #       elif keyword == "if":
        #           self.compileIf()
        #       elif keyword == "while":
        #           self.compileWhile()
        #       elif keyword == "do":
        #           self.compileDo()
        #       elif keyword == "return":
        #           self.compileReturn()
        pass

    def compileLet(self):
        """
        <letStatement> ::= 'let' <varName> [ '[' <expression> ']' ] '=' <expression> ';'
        """
        # TODO:
        # 1. 'let' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. <varName> を取得
        #    ヒント:
        #       var_name = self.tokenizer.identifier()
        #       self.tokenizer.advance()
        
        # 3. [ '[' <expression> ']' ] を処理（配列アクセスの場合）
        #    ヒント:
        #       is_array = False
        #       if (self.tokenizer.tokenType() == "SYMBOL" and
        #           self.tokenizer.symbol() == '['):
        #           is_array = True
        #           self.tokenizer.advance()
        #           self.compileExpression()  # インデックス式
        #           self.tokenizer.advance()  # ']'
        #           # 配列のベースアドレスをpush
        #           kind = self.symbol_table.kindOf(var_name)
        #           index = self.symbol_table.indexOf(var_name)
        #           segment = self._kindToSegment(kind)
        #           self.vm_writer.writePush(segment, index)
        #           self.vm_writer.writeArithmetic("add")  # ベース + インデックス
        
        # 4. '=' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 5. <expression> を処理
        #    ヒント: self.compileExpression()
        
        # 6. ';' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 7. 代入のVMコードを生成
        #    ヒント:
        #       if is_array:
        #           # 配列の場合: 計算結果をthatセグメントに保存
        #           self.vm_writer.writePop("temp", 0)
        #           self.vm_writer.writePop("pointer", 1)  # that = ベース+インデックス
        #           self.vm_writer.writePush("temp", 0)
        #           self.vm_writer.writePop("that", 0)
        #       else:
        #           # 通常の変数の場合
        #           kind = self.symbol_table.kindOf(var_name)
        #           index = self.symbol_table.indexOf(var_name)
        #           segment = self._kindToSegment(kind)
        #           self.vm_writer.writePop(segment, index)
        pass

    def compileExpression(self):
        """
        <expression> ::= <term> { ( '+' | '-' | '*' | '/' | '&' | '|' | '<' | '>' | '=' ) <term> }
        """
        # TODO:
        # 1. <term> を処理
        # 2. { ( '+' | '-' | '*' | '/' | '&' | '|' | '<' | '>' | '=' ) <term> } を処理
        #    - 演算子がある限り繰り返し
        #    - 演算子に応じてVMコードを生成
        pass

    def compileTerm(self):
        """
        <term> ::= <integerConstant> | <stringConstant> | <keywordConstant> | <varName> | <varName> '[' <expression> ']' | <subroutineCall> | '(' <expression> ')' | ( '-' | '~' ) <term>
        """
        # TODO:
        # 1. INT_CONST の場合: push constant
        # 2. STRING_CONST の場合: 文字列オブジェクトを作成
        # 3. KEYWORD の場合: true, false, null, this を処理
        # 4. IDENTIFIER の場合: 変数、配列アクセス、サブルーチン呼び出しを処理
        # 5. SYMBOL が '(' の場合: 括弧付き式
        # 6. SYMBOL が '-' または '~' の場合: 単項演算子
        pass

    def compileIf(self):
        """Step10で実装"""
        pass

    def compileWhile(self):
        """Step10で実装"""
        pass

    def compileDo(self):
        """Step11で実装"""
        pass

    def compileReturn(self):
        """Step11で実装"""
        pass

    def compileExpressionList(self):
        """
        <expressionList> ::= ( <expression> { ',' <expression> } )?
        
        Returns:
            式の数
        """
        # TODO:
        # 1. 次のトークンが ')' でなければ式がある
        #    ヒント:
        #       if (self.tokenizer.tokenType() == "SYMBOL" and
        #           self.tokenizer.symbol() == ')'):
        #           return 0  # 引数なし
        
        # 2. <expression> を処理
        #    ヒント:
        #       self.compileExpression()
        #       count = 1
        
        # 3. { ',' <expression> } を処理
        #    ヒント:
        #       while (self.tokenizer.tokenType() == "SYMBOL" and
        #              self.tokenizer.symbol() == ','):
        #           self.tokenizer.advance()
        #           self.compileExpression()
        #           count += 1
        
        # 4. 式の数を返す
        #    ヒント: return count
        pass


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_vm_step9_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".vm")

    engine = CompilationEngineVMStep9(input_path, output_path)
    print(f"出力しました: {output_path}")


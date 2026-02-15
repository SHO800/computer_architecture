"""
Step12: クラスとメソッドのコード生成
コンストラクタ、メソッド、フィールド変数のVMコード生成を実装する
"""

import sys
from step11.compilation_engine_vm_step11_answer import CompilationEngineVMStep11


class CompilationEngineVMStep12(CompilationEngineVMStep11):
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
        
        # 4. <returnType> をスキップ
        #    ヒント: Step9と同様に実装（_getType()を使用）
        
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
        #    注意: compileSubroutineBody()内で以下を実装:
        #    - ローカル変数の数を数える
        #    - function コマンドを出力
        #    - コンストラクタの場合: 
        #        n_fields = self.symbol_table.varCount("field")
        #        self.vm_writer.writePush("constant", n_fields)
        #        self.vm_writer.writeCall("Memory.alloc", 1)
        #        self.vm_writer.writePop("pointer", 0)
        #    - メソッドの場合:
        #        self.vm_writer.writePush("argument", 0)
        #        self.vm_writer.writePop("pointer", 0)
        pass

    def compileSubroutineBody(self):
        """
        <subroutineBody> ::= '{' <varDec>* <statements> '}'
        """
        # TODO:
        # 1. '{' をスキップ
        #    ヒント: self.tokenizer.advance()
        
        # 2. <varDec>* を処理してローカル変数の数を数える
        #    ヒント:
        #       n_locals = 0
        #       while (self.tokenizer.tokenType() == "KEYWORD" and
        #              self.tokenizer.keyword() == "var"):
        #           n_locals += self.compileVarDec()
        
        # 3. function コマンドを出力
        #    ヒント:
        #       full_name = f"{self.current_class_name}.{self.current_subroutine_name}"
        #       self.vm_writer.writeFunction(full_name, n_locals)
        
        # 4. コンストラクタの場合、オブジェクトを割り当て
        #    ヒント:
        #       if self.current_subroutine_kind == "constructor":
        #           n_fields = self.symbol_table.varCount("field")
        #           self.vm_writer.writePush("constant", n_fields)
        #           self.vm_writer.writeCall("Memory.alloc", 1)
        #           self.vm_writer.writePop("pointer", 0)
        
        # 5. メソッドの場合、thisを設定
        #    ヒント:
        #       elif self.current_subroutine_kind == "method":
        #           self.vm_writer.writePush("argument", 0)
        #           self.vm_writer.writePop("pointer", 0)
        
        # 6. <statements> を処理
        #    ヒント: self.compileStatements()
        
        # 7. '}' をスキップ
        #    ヒント: self.tokenizer.advance()
        pass


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compilation_engine_vm_step12_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", ".vm")

    engine = CompilationEngineVMStep12(input_path, output_path)
    print(f"出力しました: {output_path}")


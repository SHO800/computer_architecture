"""
Step8: VMWriterの実装
VMコードを出力するためのクラス
"""


class VMWriter:
    def __init__(self, output_path: str):
        """
        VMWriterを初期化する
        
        Args:
            output_path: 出力VMファイルのパス
        """
        # TODO: ファイルを開く
        # ヒント: self.out = open(output_path, "w", encoding="utf-8")
        pass

    def writePush(self, segment: str, index: int):
        """
        push segment index を出力
        
        Args:
            segment: セグメント名（constant, local, argument, this, that, temp, static, pointer）
            index: インデックス
        """
        # TODO: "push {segment} {index}" を出力
        # ヒント: self.out.write(f"push {segment} {index}\n")
        pass

    def writePop(self, segment: str, index: int):
        """
        pop segment index を出力
        
        Args:
            segment: セグメント名
            index: インデックス
        """
        # TODO: "pop {segment} {index}" を出力
        # ヒント: self.out.write(f"pop {segment} {index}\n")
        pass

    def writeArithmetic(self, command: str):
        """
        算術・論理コマンドを出力
        
        Args:
            command: コマンド名（add, sub, neg, eq, gt, lt, and, or, not）
        """
        # TODO: "{command}" を出力
        # ヒント: self.out.write(f"{command}\n")
        pass

    def writeLabel(self, label: str):
        """
        label コマンドを出力
        
        Args:
            label: ラベル名
        """
        # TODO: "label {label}" を出力
        # ヒント: self.out.write(f"label {label}\n")
        pass

    def writeGoto(self, label: str):
        """
        goto コマンドを出力
        
        Args:
            label: ラベル名
        """
        # TODO: "goto {label}" を出力
        # ヒント: self.out.write(f"goto {label}\n")
        pass

    def writeIf(self, label: str):
        """
        if-goto コマンドを出力
        
        Args:
            label: ラベル名
        """
        # TODO: "if-goto {label}" を出力
        # ヒント: self.out.write(f"if-goto {label}\n")
        pass

    def writeCall(self, name: str, nArgs: int):
        """
        call コマンドを出力
        
        Args:
            name: 関数名（クラス名.関数名）
            nArgs: 引数の数
        """
        # TODO: "call {name} {nArgs}" を出力
        # ヒント: self.out.write(f"call {name} {nArgs}\n")
        pass

    def writeFunction(self, name: str, nLocals: int):
        """
        function コマンドを出力
        
        Args:
            name: 関数名（クラス名.関数名）
            nLocals: ローカル変数の数
        """
        # TODO: "function {name} {nLocals}" を出力
        # ヒント: self.out.write(f"function {name} {nLocals}\n")
        pass

    def writeReturn(self):
        """
        return コマンドを出力
        """
        # TODO: "return" を出力
        # ヒント: self.out.write("return\n")
        pass

    def close(self):
        """ファイルを閉じる"""
        # TODO: ファイルを閉じる
        # ヒント: self.out.close()
        pass


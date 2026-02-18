"""
Step8: VMWriterの実装
VMコードを出力するためのクラス
"""


class VMWriter:
    def __init__(self, output_path: str):
        """VMWriterを初期化する"""
        self.out = open(output_path, "w", encoding="utf-8")

    def writePush(self, segment: str, index: int):
        """push segment index を出力"""
        self.out.write(f"push {segment} {index}\n")

    def writePop(self, segment: str, index: int):
        """
        pop segment index を出力
        【ここを埋めてください】"pop {segment} {index}\n" をファイルに書き出す
        """
        # TODO: pop 命令を書き出す
        self.out.write(f"pop {segment} {index}\n")
        # raise NotImplementedError("TODO: writePop を実装してください")

    def writeArithmetic(self, command: str):
        """算術・論理コマンドを出力"""
        self.out.write(f"{command}\n")

    def writeLabel(self, label: str):
        """label コマンドを出力"""
        self.out.write(f"label {label}\n")

    def writeGoto(self, label: str):
        """goto コマンドを出力"""
        self.out.write(f"goto {label}\n")

    def writeIf(self, label: str):
        """if-goto コマンドを出力"""
        self.out.write(f"if-goto {label}\n")

    def writeCall(self, name: str, nArgs: int):
        """call コマンドを出力"""
        self.out.write(f"call {name} {nArgs}\n")

    def writeFunction(self, name: str, nLocals: int):
        """function コマンドを出力"""
        self.out.write(f"function {name} {nLocals}\n")

    def writeReturn(self):
        """return コマンドを出力"""
        self.out.write("return\n")

    def close(self):
        """ファイルを閉じる"""
        self.out.close()

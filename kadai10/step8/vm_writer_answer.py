"""
Step8: VMWriterの実装（解答版）
"""


class VMWriter:
    def __init__(self, output_path: str):
        self.out = open(output_path, "w", encoding="utf-8")

    def writePush(self, segment: str, index: int):
        self.out.write(f"push {segment} {index}\n")

    def writePop(self, segment: str, index: int):
        self.out.write(f"pop {segment} {index}\n")

    def writeArithmetic(self, command: str):
        self.out.write(f"{command}\n")

    def writeLabel(self, label: str):
        self.out.write(f"label {label}\n")

    def writeGoto(self, label: str):
        self.out.write(f"goto {label}\n")

    def writeIf(self, label: str):
        self.out.write(f"if-goto {label}\n")

    def writeCall(self, name: str, nArgs: int):
        self.out.write(f"call {name} {nArgs}\n")

    def writeFunction(self, name: str, nLocals: int):
        self.out.write(f"function {name} {nLocals}\n")

    def writeReturn(self):
        self.out.write("return\n")

    def close(self):
        self.out.close()


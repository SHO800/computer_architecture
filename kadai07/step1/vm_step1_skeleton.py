"""
Step1: VMTranslator の基本骨格を作り、
       push constant n を Hack アセンブリに翻訳する。

使い方:
    python vm_step1_skeleton.py SimpleConst.vm
"""

import sys
from pathlib import Path

# ==========================
# Parser
# ==========================
class Parser:
    """
    .vm ファイルを読み込み、コメント・空行を取り除いて
    1行ずつコマンドとして提供するクラス。
    Step1 では push constant n のみ対応。
    """

    def __init__(self, input_path: Path):
        # ファイルの全行を読み込む
        raw_lines = input_path.read_text(encoding="utf-8").splitlines()

        self.lines = []
        for line in raw_lines:
            cleaned = self._clean_line(line)
            if cleaned:
                self.lines.append(cleaned)

        self.current_command = None
        self.current_index = -1

    def _clean_line(self, line: str) -> str:
        """
        コメントを除去し、前後の空白を取り除く。
        例: "push constant 7 // test" → "push constant 7"
        """
        # "//" で split して 0番目だけ使う
        if "//" in line:
            line = line.split("//", 1)[0]
        # strip() して返す
        return line.strip()  # 前後の空を消す関数

    def has_more_commands(self) -> bool:
        """
        まだコマンドが残っているか？
        """
        # current_index と lines の長さで判定
        return self.current_index + 1 < len(self.lines)

    def advance(self):
        """
        次のコマンドへ進む。
        """
        # current_index を +1 して current_command を更新
        self.current_index += 1
        self.current_command = self.lines[self.current_index]

    def command_type(self) -> str:
        """
        push constant n のとき → "C_PUSH"
        それ以外が来たら Step1 ではエラー。
        """
        if self.current_command is None:
            raise ValueError("advance() が呼ばれていません")
        
        parts = self.current_command.split()
        cmd = parts[0]

        # push なら "C_PUSH" を返す
        if cmd == "push":
            return "C_PUSH"
        
        raise NotImplementedError(f"Step1 ではこのコマンドは扱いません: {cmd}")

    def arg1(self) -> str:
        """
        push のセグメント名（ここでは constant）
        """
        parts = self.current_command.split()
        # parts[1] を返す
        return parts[1]

    def arg2(self) -> int:
        """
        push の index（ここでは定数）
        """
        parts = self.current_command.split()
        # parts[2] を int にして返す
        return int(parts[2])

# ==========================
# CodeWriter
# ==========================
class CodeWriter:
    """
    Hackアセンブリファイルを書き出すクラス。
    Step1 では push constant のみ。
    """

    def __init__(self, output_path: Path):
        # ファイルを open して self.out に保持
        self.out = output_path.open("w", encoding="utf-8")

    def write_push_constant(self, value: int):
        """
        push constant n のアセンブリを生成する。
        """
        # TODO: 下の例を self.out.write() で書く：
        #   @n
        #   D=A
        #   @SP
        #   A=M
        #   M=D
        #   @SP
        #   M=M+1
        asm = [
            f"@{value}",
            "D=A",
            "@SP",
            "A=M",
            "M=D",
            "@SP",
            "M=M+1",
        ]
        for line in asm:
            self.out.write(line + "\n")

    def close(self):
        # ファイルを閉じる
        if self.out and not self.out.closed:
            self.out.close()  # 実装済み

# ==========================
# Main
# ==========================
def main():
    if len(sys.argv) != 2:
        print("Usage: python vm_step1_skeleton.py Prog.vm")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"入力ファイルが見つかりません: {input_path}")
        sys.exit(1)

    if input_path.suffix != ".vm":
        print("拡張子 .vm のファイルを指定してください")
        sys.exit(1)

    output_path = input_path.with_suffix(".asm")

    parser = Parser(input_path)
    writer = CodeWriter(output_path)

    while parser.has_more_commands():
        parser.advance()
        ctype = parser.command_type()

        if ctype == "C_PUSH":
            segment = parser.arg1()
            index = parser.arg2()

            if segment != "constant":
                raise NotImplementedError("Step1 では push constant のみ対応")

            writer.write_push_constant(index)

        else:
            raise NotImplementedError(f"Step1 未対応: {ctype}")

    writer.close()
    print(f"出力: {output_path}")

if __name__ == "__main__":
    main()

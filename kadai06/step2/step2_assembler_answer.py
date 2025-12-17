"""
Step2: A命令(@xxx) だけを 16ビット2進数に変換するミニアセンブラ（解答例）

使い方:
    python step2_assembler_answer.py Prog.asm

仕様:
    - 入力: Hackアセンブリ(.asm)
    - 出力: Prog.hack
    - コメント行と空行は無視
    - A命令 (@10 など) だけ 16ビット機械語に変換
    - C命令などはまだ未対応なのでコメントとして出力
"""

import sys
from pathlib import Path

def is_comment_or_empty(line: str) -> bool:
    """コメント行 または 空行なら True を返す"""
    stripped = line.strip()
    return stripped == "" or stripped.startswith("//")

def is_a_command(line: str) -> bool:
    """A命令 (@xxx) かどうかを判定（ここでは xxx は 10進整数だけ）"""
    stripped = line.strip()
    if not stripped.startswith("@"):
        return False

    value_str = stripped[1:]
    # 数字だけで構成されているか？
    return value_str.isdigit()

def a_command_to_binary(line: str) -> str:
    """
    A命令1行 (@xxx) を16ビットの2進数文字列に変換する
    例: "@10" -> "0000000000001010"
    """
    stripped = line.strip()
    value_str = stripped[1:]  # 先頭の "@" を除く

    value = int(value_str)  # 10進 → int

    # 0〜32767 の範囲チェック (15ビット)
    if value < 0 or value > 32767:
        print("Error: A命令の値が範囲外です:", value)
        sys.exit(1)

    # 15ビットの2進数にフォーマット
    lower_15 = format(value, "015b")  # 例: 10 -> "000000000001010"

    # 先頭ビット0を付けて16ビットにする
    return "0" + lower_15

def main():
    if len(sys.argv) != 2:
        print("Usage: python step2_assembler_answer.py <Prog.asm>")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    if input_path.suffix != ".asm":
        print("Error: input file must have .asm extension")
        sys.exit(1)

    output_path = input_path.with_suffix(".hack")

    with input_path.open(encoding="utf-8") as fin, \
         output_path.open("w", encoding="utf-8") as fout:

        for line in fin:
            # ① コメント・空行なら無視
            if is_comment_or_empty(line):
                continue

            # ② A命令なら変換して出力
            elif is_a_command(line):
                code = a_command_to_binary(line)
                fout.write(code + "\n")

            # ③ それ以外 (C命令など) はまだ未対応
            else:
                stripped = line.rstrip("\n")
                fout.write("// TODO: unsupported: " + stripped + "\n")

    print(f"[Step2] A命令だけ変換した結果を {output_path} に書き出しました")

if __name__ == "__main__":
    main()


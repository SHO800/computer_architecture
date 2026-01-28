"""
Step3: C命令対応 & Parser/Code にモジュール分割
"""

import sys
from pathlib import Path

from parser import Parser
import code_skeleton as code

def a_command_to_binary(symbol: str) -> str:
    """
    A命令のシンボル（数値）を16ビットの2進数文字列に変換する
    """
    value = int(symbol)
    
    # 範囲チェック（0〜32767、15ビット）
    if value < 0 or value > 32767:
        print("Error: A命令の値が範囲外です:", value)
        sys.exit(1)
    
    # 15ビットの2進数にフォーマット
    lower_15 = format(value, "015b")
    
    # 先頭に0を付けて16ビットにする
    return "0" + lower_15

def main():
    if len(sys.argv) != 2:
        print("Usage: python step3_assembler.py <Prog.asm>")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    if input_path.suffix != ".asm":
        print("Error: input file must have .asm extension")
        sys.exit(1)

    output_path = input_path.with_suffix(".hack")

    parser = Parser(input_path)

    with output_path.open("w", encoding="utf-8") as fout:
        while parser.has_more_commands():
            parser.advance()
            ctype = parser.command_type()
            
            if ctype == "A":
                symbol = parser.symbol()
                bits = a_command_to_binary(symbol)
                fout.write(bits + "\n")
            
            elif ctype == "C":
                dest_mnemonic = parser.dest()
                comp_mnemonic = parser.comp()
                jump_mnemonic = parser.jump()
                
                dest_bits = code.dest(dest_mnemonic)
                comp_bits = code.comp(comp_mnemonic)
                jump_bits = code.jump(jump_mnemonic)
                
                # "111" + comp(7bit) + dest(3bit) + jump(3bit)
                machine_code = "111" + comp_bits + dest_bits + jump_bits
                fout.write(machine_code + "\n")
                
    print(f"[Step3] C命令対応アセンブラの出力を {output_path} に書き出しました")
    
if __name__ == "__main__":
    main()


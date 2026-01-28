"""
step5_assembler_skeleton.py
Step5: 完全版アセンブラ
    - ラベル(L命令)対応（第1パス）
    - 定義済みシンボル
    - 変数シンボル (i, sum など) を RAM16〜 に自動割り当て
"""

import sys
from pathlib import Path

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "step4"))
sys.path.insert(0, str(Path(__file__).parent.parent / "step3"))
from parser_step4_skeleton import Parser
from symbol_table_step5_skeleton import SymbolTable
import code_skeleton as code

def a_value_to_binary(value: int) -> str:
    """
    A命令の数値 (0〜32767) を 16ビット2進数に変換する
    """
    if value < 0 or value > 32767:
        print("Error: A命令の値が範囲外です:", value)
        sys.exit(1)
    lower_15 = format(value, "015b")
    return "0" + lower_15

def first_pass(input_path: Path, symtab: SymbolTable) -> None:
    """
    Step4 と同じ:
        - ラベル (XXX) を見つけたら、その時点の ROMアドレスを登録
    """
    parser = Parser(input_path)
    rom_address = 0

    while parser.has_more_commands():
        parser.advance()
        ctype = parser.command_type()

        if ctype == "L":
            symbol = parser.symbol()
            symtab.add_entry(symbol, rom_address)
        else:
            # A or C 命令なら rom_address を 1 増やす
            rom_address += 1
        



def second_pass(input_path: Path, symtab: SymbolTable, output_path: Path) -> None:
    """
    第2パス:
        - A/C命令だけを実際に .hack に出力
        - A命令:
            - 数値ならそのまま
            - そうでなければ:
                - 既存のシンボルならそのアドレス
                - 未登録なら新しい変数として登録 (RAM16〜)
    """
    parser = Parser(input_path)

    with output_path.open("w", encoding="utf-8") as fout:
        while parser.has_more_commands():
            parser.advance()
            ctype = parser.command_type()

            if ctype == "A":
                symbol = parser.symbol()
                if symbol.isdigit():
                    value = int(symbol)
                else:
                    # ここが Step4 からの変更点
                    if symtab.contains(symbol):  # シンボル定義済みなら
                        value = symtab.get_address(symbol)  # 定義したものを使う
                    else:  # 未定義なら
                        value = symtab.add_variable(symbol) # 定義する  
                

                code_bits = a_value_to_binary(value)
                fout.write(code_bits + "\n")  # 書き込み

            elif ctype == "C":
                dest_mnemonic = parser.dest()
                comp_mnemonic = parser.comp()
                jump_mnemonic = parser.jump()

                dest_bits = code.dest(dest_mnemonic)
                comp_bits = code.comp(comp_mnemonic)
                jump_bits = code.jump(jump_mnemonic)

                machine_code = "111" + comp_bits + dest_bits + jump_bits
                fout.write(machine_code + "\n")

            elif ctype == "L":
                # ラベル定義は出力しない
                continue
    

def main():
    if len(sys.argv) != 2:
        print("Usage: python step5_assembler_skeleton.py <Prog.asm>")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    if input_path.suffix != ".asm":
        print("Error: input file must have .asm extension")
        sys.exit(1)

    output_path = input_path.with_suffix(".hack")

    symtab = SymbolTable()  # シンボル保管テーブルを定義

    # 第1パス: ラベルを登録
    first_pass(input_path, symtab)

    # 第2パス: A/C命令を変換（変数シンボルもここで処理）
    second_pass(input_path, symtab, output_path)

    print(f"[Step5] 完全版アセンブラの出力を {output_path} に書き出しました")

if __name__ == "__main__":
    main()


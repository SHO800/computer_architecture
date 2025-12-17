"""
step4_assembler_skeleton.py
Step4: 2パス方式で ラベル(L命令) に対応するアセンブラ

仕様:
    - 第1パス: ラベル (XXX) を見つけて ROM アドレスを SymbolTable に登録
    - 第2パス: A/C命令だけを実際に機械語に変換
      - @123 のような数値
      - @LOOP のようなラベル（SymbolTable からアドレス取得）
    - 変数シンボル (i, sum) や SP/LCL などはまだ扱わない
"""

import sys
from pathlib import Path

from parser_step4_skeleton import Parser
from symbol_table_skeleton import SymbolTable
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "step3"))
import code_skeleton as code

def a_value_to_binary(value: int) -> str:
    """
    A命令の数値 (0〜32767) を 16ビット2進数に変換する
    """
    # TODO: 範囲チェック
    # if value < 0 or value > 32767:
    #     print("Error: A命令の値が範囲外です:", value)
    #     sys.exit(1)
    # lower_15 = format(value, "?????")
    # return "?" + lower_15
    return "0000000000000000"  # 仮

def first_pass(input_path: Path, symtab: SymbolTable) -> None:
    """
    第1パス:
        - ROMアドレスカウンタ rom_address を 0 からスタート
        - ラベル L命令 (XXX) を見つけたら SymbolTable に登録
        - A/C命令を見つけたら rom_address += 1
    """
    parser = Parser(input_path)
    # rom_address = 0

    # while parser.has_more_commands():
    #     parser.advance()
    #     ctype = parser.command_type()
    #
    #     if ctype == "L":
    #         # (XXX) の XXX を取り出して、現在の rom_address を登録
    #         symbol = parser.symbol()
    #         # symtab.add_entry(    ,      )
    #     else:
    #         # A or C 命令なら、実際の命令が1つ増える
    #         # rom_address += ?
    #         pass

    # optional: print で中身を確認してもよい（授業用）
    # print("[DEBUG] symtab after first_pass:", symtab._table)

def second_pass(input_path: Path, symtab: SymbolTable, output_path: Path) -> None:
    """
    第2パス:
        - A/C命令をバイナリに変換して .hack に書き出す
        - L命令は出力しない (スキップ)
        - A命令の xxx が
            - 数値なら int(xxx)
            - そうでなければ シンボルとして symtab からアドレス取得
    """
    parser = Parser(input_path)

    with output_path.open("w", encoding="utf-8") as fout:
        # while parser.has_more_commands():
        #     parser.advance()
        #     ctype = parser.command_type()
        #
        #     if ctype == "A":
        #         symbol = parser.symbol()
        #         if symbol.isdigit():
        #             value = int(symbol)
        #         else:
        #             # ラベルシンボルとして SymbolTable から取得
        #             # value = symtab.get_address(   )
        #             # （存在しない場合はエラーにする想定）
        #             pass
        #
        #         code_bits = a_value_to_binary(value)
        #         fout.write(code_bits + "\n")
        #
        #     elif ctype == "C":
        #         dest_mnemonic = parser.dest()
        #         comp_mnemonic = parser.comp()
        #         jump_mnemonic = parser.jump()
        #
        #         dest_bits = code.dest(dest_mnemonic)
        #         comp_bits = code.comp(comp_mnemonic)
        #         jump_bits = code.jump(jump_mnemonic)
        #
        #         machine_code = "111" + comp_bits + dest_bits + jump_bits
        #         fout.write(machine_code + "\n")
        #
        #     elif ctype == "L":
        #         # ラベル命令は出力しない
        #         continue
        pass

def main():
    if len(sys.argv) != 2:
        print("Usage: python step4_assembler_skeleton.py <Prog.asm>")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    if input_path.suffix != ".asm":
        print("Error: input file must have .asm extension")
        sys.exit(1)

    output_path = input_path.with_suffix(".hack")

    symtab = SymbolTable()

    # 第1パス: ラベルを集める
    first_pass(input_path, symtab)

    # 第2パス: 実際に機械語を生成
    second_pass(input_path, symtab, output_path)

    print(f"[Step4] ラベル対応アセンブラの出力を {output_path} に書き出しました")

if __name__ == "__main__":
    main()


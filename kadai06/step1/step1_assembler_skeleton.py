"""
Step1: Hack Assembler の全体の流れだけ作る（まだ変換しない）

使い方:
    python step1_assembler_skeleton.py Prog.asm

期待する動き:
    - Prog.asm を読み込む
    - Prog.hack という名前のファイルを作る
    - とりあえず各行をそのまま or 行番号付きで書き出す
"""

import sys
from pathlib import Path

def main():
    # ① コマンドライン引数から .asm ファイル名を受け取る
    if len(sys.argv) < 2:
        print("Usage: python step1_assembler_skeleton.py <Prog.asm>")
        sys.exit(1)        

    # TODO: 引数から Path オブジェクトを作る
    input_path = Path(sys.argv[1])

    # TODO: 拡張子が .asm かどうかチェックする
    if input_path.suffix != ".asm":
        print("Error: input file must have .asm extension")
        sys.exit(1)


    # TODO: 出力ファイル名を決める（同じ名前で拡張子だけ .hack にする）
    output_path = input_path.with_suffix(".hack")

    if  "-o" in sys.argv:
        if len(sys.argv) <= sys.argv.index("-o") + 1:
            print("Error: Missing output file name.")
            sys.exit(1)
        output_path = Path(sys.argv[sys.argv.index("-o") + 1])    
        sys.argv.remove("-o")
    
    
    # ② ファイルを開いて 1 行ずつ読む
    try:
        with input_path.open(encoding="utf-8") as fin, \
             output_path.open("w", encoding="utf-8") as fout:
            
            # TODO: 行番号付きでコピーする（行番号は 1 から）
            for line_num, line in enumerate(fin, start=1):
                stripped = line.rstrip("\n")
                # 例: "// 0001: @2" のように書き出す
                fout.write(f"{line_num:04d}: {stripped}\n")
    except Exception as e:
        if e.args[0] == 2:
            # 発展1: ファイルが存在しない場合
            print("Error: input file doesn't exist.")
            sys.exit(1)
        if e.args[0] == 13:
            # 発展1: 読み取り権限がない場合
            print("Error: Permission denied.")
            sys.exit(1)
        
            

    # ③ 正常終了メッセージ（任意）
    print(f"Wrote dummy output to {output_path}")

if __name__ == "__main__":
    main()


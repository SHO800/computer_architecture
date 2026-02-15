# test_vm_write.py
import os
from pathlib import Path
from vm_writer_answer import VMWriter  

def main():
    # step8ディレクトリ内にdemo.vmを出力
    script_dir = Path(__file__).parent
    output_path = script_dir / "test.vm"
    w = VMWriter(str(output_path))

    # 10 + 20 を計算して local 0 に入れる
    w.writePush("constant", 10)
    w.writePush("constant", 20)
    w.writeArithmetic("add")
    w.writePop("local", 0)

    # 簡単なラベルとジャンプ
    w.writeLabel("LOOP_START")
    w.writeGoto("LOOP_START")

    # call / function / return も “文字列として出る” ことを確認
    w.writeFunction("Main.main", 0)
    w.writeCall("Math.multiply", 2)
    w.writeReturn()

    w.close()

    print(f"test.vm を開いて中身を確認してください。")
    print(f"出力先: {output_path}")

if __name__ == "__main__":
    main()

Step6: プログラム制御フロー（label, goto, if-goto）

【目的】
プログラムの制御フローを実装するため、label, goto, if-gotoコマンドを実装します。

【実行方法】
python vm_step6_skeleton.py test.vm

【出力】
test.asm が生成されます（label, goto, if-gotoがアセンブリコードに変換されます）

【実装内容】
- label コマンドの実装（ラベルの定義）
- goto コマンドの実装（無条件ジャンプ）
- if-goto コマンドの実装（条件付きジャンプ）
- ラベル名の管理（関数名との組み合わせ）
- Parserの拡張（parser_step6_answer.pyは提供済み）

【必要なファイル】
- parser_step6_answer.py（提供済み）
- vm_step6_skeleton.py（実装が必要）

【出力結果の確認】
生成されたtest.asmが正解ファイルtest.asm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.asm test.asm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.asm test.asm.expected

正解ファイルと一致していれば、実装は正しく動作しています。


【検証】
> cmd /c fc test.asm test.asm.expected

Comparing files test.asm and TEST.ASM.EXPECTED
FC: no differences encountered

→ OK

Step7: 関数定義（function）

【目的】
関数定義（function）コマンドを実装します。

【実行方法】
python vm_step7_skeleton.py test.vm

【出力】
test.asm が生成されます（functionコマンドがアセンブリコードに変換されます）

【実装内容】
- function コマンドの実装
- 関数名とローカル変数の数の取得
- ローカル変数の初期化（0で初期化）
- 関数ラベルの生成
- Parserの拡張（parser_step7_answer.pyは提供済み）

【必要なファイル】
- parser_step7_answer.py（提供済み）
- vm_step7_skeleton.py（実装が必要）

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
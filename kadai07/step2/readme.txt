Step2: 算術・論理コマンドの実装

【目的】
add, sub, neg, eq, gt, lt, and, or, not コマンドを実装します。

【実行方法】
python vm_step2_skeleton.py test.vm

【出力】
test.asm が生成されます（算術・論理コマンドがアセンブリコードに変換されます）

【実装内容】
- 算術コマンド（add, sub, neg）の実装
- 論理コマンド（and, or, not）の実装
- 比較コマンド（eq, gt, lt）の実装
- スタック操作（pop 2つ、push 1つ）
- Parserの拡張（parser_step2_answer.pyは提供済み）

【必要なファイル】
- parser_step2_answer.py（提供済み）
- vm_step2_skeleton.py（実装が必要）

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
***** test.asm
***** TEST.ASM.EXPECTED

*****

→ OK
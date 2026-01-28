Step3: メモリセグメント（local, argument, this, that）のpush/pop

【目的】
local, argument, this, that セグメントのpush/popを実装します。

【実行方法】
python vm_step3_skeleton.py test.vm

【出力】
test.asm が生成されます（メモリセグメントのpush/popがアセンブリコードに変換されます）

【実装内容】
- push local i の実装
- pop local i の実装
- push argument i の実装
- pop argument i の実装
- push this i の実装
- pop this i の実装
- push that i の実装
- pop that i の実装
- Parserの拡張（parser_step3_answer.pyは提供済み）

【必要なファイル】
- parser_step3_answer.py（提供済み）
- vm_step3_skeleton.py（実装が必要）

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
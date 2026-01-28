Step4: メモリセグメント（temp, pointer, static）のpush/pop

【目的】
temp, pointer, static セグメントのpush/popを実装します。

【実行方法】
python vm_step4_skeleton.py test.vm

【出力】
test.asm が生成されます（temp, pointer, staticのpush/popがアセンブリコードに変換されます）

【実装内容】
- push temp i の実装（R5-R12を使用）
- pop temp i の実装
- push pointer 0/1 の実装（THIS/THATポインタ）
- pop pointer 0/1 の実装
- push static i の実装（グローバル変数）
- pop static i の実装
- Parserの拡張（parser_step4_answer.pyは提供済み）

【必要なファイル】
- parser_step4_answer.py（提供済み）
- vm_step4_skeleton.py（実装が必要）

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
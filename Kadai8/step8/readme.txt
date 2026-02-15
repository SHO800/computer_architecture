Step8: 関数呼び出し（call）

【目的】
関数呼び出し（call）コマンドを実装します。

【実行方法】
python vm_step8_skeleton.py test.vm

【出力】
test.asm が生成されます（callコマンドがアセンブリコードに変換されます）

【実装内容】
- call コマンドの実装
- 呼び出し元の状態の保存（LCL, ARG, THIS, THAT, 戻りアドレス）
- 引数の設定
- ジャンプ先の設定
- 呼び出しカウンタの管理
- Parserの拡張（parser_step8_answer.pyは提供済み）

【必要なファイル】
- parser_step8_answer.py（提供済み）
- vm_step8_skeleton.py（実装が必要）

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
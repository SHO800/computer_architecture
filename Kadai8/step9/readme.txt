Step9: 関数リターン（return）

【目的】
関数リターン（return）コマンドを実装します。

【実行方法】
python vm_step9_skeleton.py test.vm

【出力】
test.asm が生成されます（returnコマンドがアセンブリコードに変換されます）

【実装内容】
- return コマンドの実装
- 戻り値の取得と配置
- 呼び出し元の状態の復元（LCL, ARG, THIS, THAT, SP）
- 戻りアドレスへのジャンプ
- Parserの拡張（parser_step9_answer.pyは提供済み）

【必要なファイル】
- parser_step9_answer.py（提供済み）
- vm_step9_skeleton.py（実装が必要）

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
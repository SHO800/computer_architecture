Step10: 制御構文のコード生成

【目的】
if文とwhile文のVMコード生成を実装します。

【実行方法】
python compilation_engine_vm_step10_skeleton.py test.jack

【出力】
test.vm が生成されます（if文とwhile文がVMコードに変換されます）

【実装内容】
- if文のコード生成（compileIf）
- while文のコード生成（compileWhile）
- ラベルの生成と管理
- 条件分岐のVMコード生成
- ジャンプ命令の生成

【出力結果の確認】
生成されたtest.vmが正解ファイルtest.vm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.vm test.vm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.vm test.vm.expected

正解ファイルと一致していれば、実装は正しく動作しています。



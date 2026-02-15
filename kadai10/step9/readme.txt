Step9: 式とlet文のコード生成

【目的】
構文解析の結果からVMコードを生成する機能を実装します（式とlet文のみ）。

【実行方法】
python compilation_engine_vm_step9_skeleton.py test.jack

【出力】
test.vm が生成されます（式とlet文がVMコードに変換されます）

【実装内容】
- 式のコード生成（compileExpression, compileTerm）
- let文のコード生成（compileLet）
- 変数のpush/pop
- 算術・論理演算のVMコード生成
- 配列アクセスのVMコード生成

【出力結果の確認】
生成されたtest.vmが正解ファイルtest.vm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.vm test.vm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.vm test.vm.expected

正解ファイルと一致していれば、実装は正しく動作しています。



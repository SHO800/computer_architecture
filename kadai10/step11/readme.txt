Step11: 関数呼び出しのコード生成

【目的】
do文とreturn文、サブルーチン呼び出しのVMコード生成を実装します。

【実行方法】
python compilation_engine_vm_step11_skeleton.py test.jack

【出力】
test.vm が生成されます（do文とreturn文がVMコードに変換されます）

【実装内容】
- do文のコード生成（compileDo）
- return文のコード生成（compileReturn）
- サブルーチン呼び出しのコード生成（compileSubroutineCall）
- メソッド呼び出しの処理
- 関数呼び出しの処理

【出力結果の確認】
生成されたtest.vmが正解ファイルtest.vm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.vm test.vm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.vm test.vm.expected

正解ファイルと一致していれば、実装は正しく動作しています。



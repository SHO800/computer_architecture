Step12: クラスとメソッドのコード生成

【目的】
コンストラクタ、メソッド、フィールド変数のVMコード生成を実装します。

【実行方法】
python compilation_engine_vm_step12_skeleton.py test.jack

【出力】
test.vm が生成されます（クラス、メソッド、コンストラクタがVMコードに変換されます）

【実装内容】
- コンストラクタのコード生成（Memory.allocの呼び出し）
- メソッドのコード生成（thisポインタの設定）
- フィールド変数の処理
- オブジェクトの割り当て
- 完全なコンパイラの実装

【出力結果の確認】
生成されたtest.vmが正解ファイルtest.vm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.vm test.vm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.vm test.vm.expected

正解ファイルと一致していれば、実装は正しく動作しています。



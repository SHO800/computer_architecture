Step4: 構文解析の基本

【目的】
構文解析器（CompilationEngine）の基本実装を行い、クラスとサブルーチンの構文解析を実装します。

【実行方法】
python compilation_engine_step4_skeleton.py test.jack

【出力】
test.xml が生成されます（構文木がXML形式で出力されます）

【実装内容】
- compileClass の実装
- compileClassVarDec の実装
- compileSubroutine の実装
- compileParameterList の実装
- compileSubroutineBody の実装
- compileVarDec の実装

【出力結果の確認】
生成されたtest.xmlが正解ファイルtest.xml.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.xml test.xml.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.xml test.xml.expected

正解ファイルと一致していれば、実装は正しく動作しています。

【検証】
> python .\check_output.py

[OK] ファイルが一致しました

→ ok


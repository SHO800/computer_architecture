Step5: 式の構文解析

【目的】
式（expression）と項（term）の構文解析を実装します。

【実行方法】
python compilation_engine_step5_skeleton.py test.jack

【出力】
test.xml が生成されます（式と項を含む構文木がXML形式で出力されます）

【実装内容】
- compileExpression の実装
- compileTerm の実装
- compileExpressionList の実装
- 演算子の処理（+, -, *, /, &, |, <, >, =）
- 単項演算子の処理（-, ~）
- 配列アクセスの処理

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



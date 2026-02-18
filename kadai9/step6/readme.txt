Step6: 文の構文解析

【目的】
文（statement）の構文解析を実装します。

【実行方法】
python compilation_engine_step6_skeleton.py test.jack

【出力】
test.xml が生成されます（文を含む構文木がXML形式で出力されます）

【実装内容】
- compileLet の実装（let文）
- compileIf の実装（if文）
- compileWhile の実装（while文）
- compileStatements の実装（文のリスト）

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


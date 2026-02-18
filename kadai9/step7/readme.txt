Step7: 構文解析の完成

【目的】
構文解析器を完成させ、すべてのJack言語の構文を正しく解析できるようにします。

【実行方法】
python compilation_engine_step7_skeleton.py test.jack

【出力】
test.xml が生成されます（完全な構文木がXML形式で出力されます）

【実装内容】
- compileDo の実装（do文）
- compileReturn の実装（return文）
- すべての構文要素の統合
- エラーハンドリングの追加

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
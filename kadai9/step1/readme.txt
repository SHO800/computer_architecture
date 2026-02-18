Step1: Jack言語の概要と前知識、字句解析の基本

【目的】
Jack言語の概要を理解し、字句解析器（JackTokenizer）の基本実装を行います。

【実行方法】
python jack_tokenizer_skeleton.py test.jack

【出力】
testT.xml（一般形：<入力ファイル名>T.xml）が生成されます（トークン列がXML形式で出力されます）

【実装内容】
- Jack言語の概要理解
- 前知識の習得（文脈自由文法、BNF記法、構文木、再帰下降アルゴリズム）
- 基本的なトークン化（キーワード、識別子、記号、整数定数）
- XML出力の実装

【必要な知識】
- 文脈自由文法（CFG）
- BNF記法
- 構文木
- 再帰下降アルゴリズム

【出力結果の確認】
生成されたtestT.xmlが正解ファイルtestT.xml.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc testT.xml testT.xml.expected

方法3: Linux/Macのdiffコマンドで確認
  diff testT.xml testT.xml.expected

正解ファイルと一致していれば、実装は正しく動作しています。

【検証】
> python .\check_output.py

[OK] ファイルが一致しました

→ ok

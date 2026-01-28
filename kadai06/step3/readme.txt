Step3: C命令の変換とParser/Codeモジュールの実装

【目的】
C命令を機械語に変換する機能を実装し、ParserとCodeモジュールに分割します。

【実行方法】
python step3_assembler.py test.asm

【出力】
test.hack が生成されます（A命令とC命令が変換されます）

【実装内容】
- Parserモジュール（parser.py）: アセンブリコードを解析
- Codeモジュール（code_skeleton.py）: C命令の各部分を2進数に変換
  - dest（宛先）の変換
  - comp（計算）の変換
  - jump（ジャンプ）の変換
- step3_assembler.py: メイン処理

【必要なファイル】
- parser.py（提供済み）
- code_skeleton.py（実装が必要）
- step3_assembler.py（提供済み）

【実行結果】
---------- test.hack ---------- 
0000000000001010
1110110000010000
0000000000010100
1110000010010000
0000000000000000
1110001100001000
1110101010000111
------------------------------

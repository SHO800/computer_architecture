Step5: 完全版アセンブラ（変数シンボル & 定義済みシンボル対応）

【目的】
変数シンボルと定義済みシンボルに対応した完全版アセンブラを実装します。

【実行方法】
python step5_assembler_skeleton.py test.asm

【出力】
test.hack が生成されます（すべてのシンボルが適切に解決されます）

【実装内容】
- 第1パス: ラベル (XXX) を見つけてROMアドレスをSymbolTableに登録（Step4と同じ）
- 第2パス: A/C命令を実際に機械語に変換
  - @123 のような数値はそのまま変換
  - @LOOP のようなラベルはSymbolTableからアドレスを取得
  - @R0 のような定義済みシンボルはSymbolTableからアドレスを取得
  - @i のような変数シンボルはRAM16から順に自動割り当て
- SymbolTableモジュール: 
  - 定義済みシンボルの初期化（SP, LCL, ARG, THIS, THAT, R0-R15, SCREEN, KBD）
  - 変数シンボルの自動割り当て（RAM16から開始）
  - 既存変数の再利用
- Parserモジュール: Step4と同じ（L命令の解析に対応）

【必要なファイル】
- parser_step4_skeleton.py（step4で実装済み、またはanswer版を使用）
- symbol_table_step5_skeleton.py（実装が必要）
- step5_assembler_skeleton.py（実装が必要）
- code_skeleton.py（step3で実装済み、またはanswer版を使用）

【定義済みシンボル一覧】
| シンボル | アドレス | 説明 |
| --- | --- | --- |
| SP | 0 | スタックポインタ |
| LCL | 1 | ローカル変数のベースアドレス |
| ARG | 2 | 引数のベースアドレス |
| THIS | 3 | 現在のオブジェクトのベースアドレス |
| THAT | 4 | 配列のベースアドレス |
| R0〜R15 | 0〜15 | 汎用レジスタ |
| SCREEN | 16384 | スクリーンメモリの開始アドレス |
| KBD | 24576 | キーボードのアドレス |

【変数割り当てのルール】
1. 最初の変数のアドレス: RAM[16]
2. 新しい変数のアドレス: 前の変数のアドレス + 1
3. 既存変数の再利用: 同じ変数名が再度出現した場合は、既存のアドレスを使用

例:
@i      // 変数i → RAM[16]
M=1
@sum    // 変数sum → RAM[17]
M=0
@i      // 既存の変数i → RAM[16]（再利用）
D=M

【検証方法】
step5_assembler_skeleton.pyで生成したhackファイルが正しいか確認する方法：

1. ref_asm_and_hackディレクトリから正しいhackファイルを持ってくる:
   （例) Rect.hack
   → これを Rect_reference.hack にリネーム推奨

2. step5_assembler_skeleton.pyでhackファイルを生成:
   python step5_assembler_skeleton.py Rect.asm
   → Rect.hack が生成されます

3. 2つのhackファイルを比較:
   - Windowsの場合:
     fc Rect.hack Rect_reference.hack
   - Linux/Macの場合:
     diff Rect.hack Rect_reference.hack

4. 比較結果:
   - 完全に一致していれば、step5_assembler_skeleton.pyは正しく実装されています
   - 差分がある場合は、step5_assembler_skeleton.pyの実装を確認してください

【公式テストプログラム】
完成したアセンブラは、以下の公式テストプログラムで動作確認します：
- Add.asm - 簡単な加算プログラム
- Max.asm - 2つの数の最大値を求める
- Rect.asm - 長方形を描画
- Pong.asm - ポンゲーム（大規模プログラム）

各プログラムを変換し、ref_asm_and_hackディレクトリにある　正解.hackファイルと比較します。

【よくある間違い】
1. 変数の重複割り当て
   - 原因: contains()でチェックせずに毎回新しいアドレスを割り当て
   - 対処: add_variable()で既存チェックを実装

2. 定義済みシンボルの登録忘れ
   - 原因: _init_predefined_symbols()を呼び忘れ
   - 対処: __init__()で必ず呼ぶ

3. 変数アドレスの開始位置の間違い
   - 原因: 16ではなく0から開始してしまう
   - 対処: _next_variable_address = 16で初期化

【diff (PowerShell)】
> diff Add.asm ..\..\ref_asm_and_hack\Add.asm

InputObject                    SideIndicator
-----------                    -------------
..\..\ref_asm_and_hack\Add.asm =>
Add.asm                        <=


> diff Max.asm ..\..\ref_asm_and_hack\Max.asm

InputObject                    SideIndicator
-----------                    -------------
..\..\ref_asm_and_hack\Max.asm =>
Max.asm                        <=


> diff Pong.asm ..\..\ref_asm_and_hack\Pong.asm

InputObject                     SideIndicator
-----------                     -------------
..\..\ref_asm_and_hack\Pong.asm =>
Pong.asm                        <=



→ 全て一致.
Step4: 2パス方式とラベルシンボルの実装

【目的】
ラベル（L命令）に対応するため、2パス方式を実装し、ラベルシンボルをROMアドレスに解決します。

【実行方法】
python step4_assembler_skeleton.py test.asm

【出力】
test.hack が生成されます（ラベルがROMアドレスに変換されます）

【実装内容】
- 第1パス: ラベル (XXX) を見つけてROMアドレスをSymbolTableに登録
  - L命令（ラベル定義）を見つけたら、その時点のROMアドレスをシンボルテーブルに登録
  - A命令・C命令が出現したら、ROMアドレスを1増やす
- 第2パス: A/C命令を実際に機械語に変換
  - @123 のような数値はそのまま変換
  - @LOOP のようなラベルはSymbolTableからアドレスを取得して変換
- SymbolTableモジュール: シンボル名とアドレスの対応を管理
- Parserモジュール: L命令（ラベル定義）の解析に対応

【必要なファイル】
- parser_step4_skeleton.py（実装が必要）
- symbol_table_skeleton.py（実装が必要）
- step4_assembler_skeleton.py（実装が必要）
- code_skeleton.py（step3で実装済み）

【注意事項】
- 変数シンボル（i, sumなど）や定義済みシンボル（SP, LCLなど）はまだ扱わない
- ラベルシンボルのみを扱う

【検証方法】
step4_assembler_skeleton.pyで生成したhackファイルが正しいか確認する方法：

1. ref_asm_and_hackディレクトリから正しいhackファイルを持ってくる:
   （例) Rect.hack
   → これを Rect_reference.hack にリネーム推奨

2. step4_assembler_skeleton.pyでhackファイルを生成:
   python step4_assembler_skeleton.py Rect.asm
   → Rect.hack が生成されます

3. 2つのhackファイルを比較:
   - Windowsの場合:
     fc Rect.hack Rect_reference.hack
   - Linux/Macの場合:
     diff Rect.hack Rect_reference.hack

4. 比較結果:
   - 完全に一致していれば、step4_assembler_skeleton.pyは正しく実装されています
   - 差分がある場合は、step4_assembler_skeleton.pyの実装を確認してください
------------------------
[例] fc test.hack test_correct.hack
 ファイル test.hack と TEST_CORRECT.HACK を比較しています
 FC: 相違点は検出されませんでした

【diff(powershell)】
> diff test.hack test_correct.hack

InputObject       SideIndicator
-----------       -------------
test_correct.hack =>
test.hack         <=


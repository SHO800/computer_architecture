Step5: 算術・メモリアクセスの統合テスト

【目的】
これまでに実装した機能を統合し、完全な算術・メモリアクセス機能を完成させます。

【実行方法】
python vm_step5_skeleton.py test.vm

【出力】
test.asm が生成されます（すべての算術・メモリアクセスコマンドが変換されます）

【実装内容】
- すべての算術・論理コマンドの統合
- すべてのメモリセグメントのpush/popの統合
- エラーハンドリングの追加
- コードの整理と最適化

【出力結果の確認】
生成されたtest.asmが正解ファイルtest.asm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc test.asm test.asm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff test.asm test.asm.expected

正解ファイルと一致していれば、実装は正しく動作しています。

【検証】
> cmd /c fc test.asm test.asm.expected

Comparing files test.asm and TEST.ASM.EXPECTED
***** test.asm
***** TEST.ASM.EXPECTED

*****

→ OK
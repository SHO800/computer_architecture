Step10: ブートストラップと多ファイル対応

【目的】
ブートストラップコードの生成と複数のVMファイルの処理を実装します。

【実行方法】
python vm_step10_skeleton.py Sys.vm Main.vm

【出力】
Sys.asm が生成されます（複数のVMファイルが1つのアセンブリファイルに統合されます）

【実装内容】
- ブートストラップコードの生成（SP=256, call Sys.init）
- 複数のVMファイルの処理
- ファイル名の管理（static変数の名前空間）
- すべてのVMコマンドの統合
- Parserの拡張（parser_step10_answer.pyは提供済み）

【必要なファイル】
- parser_step10_answer.py（提供済み）
- vm_step10_skeleton.py（実装が必要）
- Sys.vm（テストファイル）
- Main.vm（テストファイル）

【出力結果の確認】
生成されたSys.asmが正解ファイルSys.asm.expectedと一致するか確認します。

方法1: Pythonスクリプトで確認（推奨）
  python check_output.py

方法2: Windowsのfcコマンドで確認（コマンドプロンプトで実行）
  cmd /c fc Sys.asm Sys.asm.expected

方法3: Linux/Macのdiffコマンドで確認
  diff Sys.asm Sys.asm.expected

正解ファイルと一致していれば、実装は正しく動作しています。

【検証】
> cmd /c fc "Sys.asm" "Sys.asm.expected"
 
Comparing files Sys.asm and SYS.ASM.EXPECTED
FC: no differences encountered

→ OK

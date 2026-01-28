Step1: push constant の実装

【目的】
VM言語の「push constant n」コマンドをHackアセンブリコードに変換します。

【実行方法】
python vm_step1_skeleton.py test.vm

【出力】
test.asm が生成されます（push constant がアセンブリコードに変換されます）

【実装内容】
- VMファイルの読み込み
- コメントと空行の処理
- push constant n コマンドの認識
- スタックポインタ（SP）の操作
- アセンブリコードの生成

【VMコマンド例】
push constant 7
→ @7, D=A, @SP, A=M, M=D, @SP, M=M+1 に変換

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
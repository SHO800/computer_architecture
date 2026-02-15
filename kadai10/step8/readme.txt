Step8: コード生成の基本

【目的】
VMコード生成の基本実装を行い、VMWriterとSymbolTableを実装します。

【実行方法】
このstepでは、VMWriterとSymbolTableの実装のみを行います。
次のstepでこれらを使用してコード生成を行います。

【出力】
このstepでは、直接的な出力ファイルは生成されません。
実装したクラスは次のstepで使用されます。

【実装内容】
- VMWriterクラス（vm_writer_skeleton.py）の実装
  - writePush, writePop, writeArithmetic, writeLabel, writeGoto, writeIf, writeCall, writeFunction, writeReturn
- SymbolTableクラス（symbol_table_skeleton.py）の実装
  - define, varCount, kindOf, typeOf, indexOf
  - startSubroutine（サブルーチンスコープの開始）

【出力結果の確認】
実装したクラスが正しく動作するかは、テストコードで確認できます。

**VMWriterのテスト**
```bash
python test_vm_write.py
```
実行後、`test.vm`ファイルが生成されます。ファイルを開いて、VMコードが正しく出力されているか確認してください。

**SymbolTableのテスト**
```bash
python test_symbol_table.py
```
実行後、コンソールに変数の情報（種類、型、インデックス）が表示されます。スコープの管理が正しく動作しているか確認してください。

**注意：** テストコードは`vm_writer_answer.py`と`symbol_table_answer.py`をimportしていますが、実装時は`skeleton`ファイルを完成させてから、テストコードのimportを`skeleton`に変更してテストしてください。

実装したクラスが正しく動作するかは、次のstep（Step9）でも確認できます。
Step9でコンパイラを実行し、正しくVMコードが生成されれば、Step8の実装は正しく動作しています。



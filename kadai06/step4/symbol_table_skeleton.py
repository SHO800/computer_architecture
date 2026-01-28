"""
symbol_table_skeleton.py
Step4: ラベル用の SymbolTable（変数はまだ扱わない）

役割:
    - シンボル名 → 数値アドレス の対応を保存する
"""

class SymbolTable:
    def __init__(self):
        # TODO: 内部に dict を1つ持つ
        self._table: dict[str, int] = {    }

    def add_entry(self, symbol: str, address: int) -> None:
        """
        シンボル symbol をアドレス address で登録する
        """
        # TODO: symbolの場所を dict に登録する
        self._table[symbol] = address

    def contains(self, symbol: str) -> bool:
        """
        シンボル symbol が登録済みなら True
        """
        return (symbol in self._table)

    def get_address(self, symbol: str) -> int:
        """
        シンボル symbol に対応するアドレスを返す
        （存在しない場合の扱いは Step5 で拡張）
        """
        return self._table[symbol]


"""
symbol_table_skeleton.py
Step4: ラベル用の SymbolTable（変数はまだ扱わない）

役割:
    - シンボル名 → 数値アドレス の対応を保存する
"""

class SymbolTable:
    def __init__(self):
        # TODO: 内部に dict を1つ持つ
        # self._table = {    }
        pass

    def add_entry(self, symbol: str, address: int) -> None:
        """
        シンボル symbol をアドレス address で登録する
        """
        # TODO: dict に登録する
        # self._table[    ] =
        pass

    def contains(self, symbol: str) -> bool:
        """
        シンボル symbol が登録済みなら True
        """
        # return      in self._table
        return False  # 仮

    def get_address(self, symbol: str) -> int:
        """
        シンボル symbol に対応するアドレスを返す
        （存在しない場合の扱いは Step5 で拡張）
        """
        # return self._table[      ]
        return -1  # 仮


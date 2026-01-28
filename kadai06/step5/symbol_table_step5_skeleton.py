"""
symbol_table_step5_skeleton.py
Step5: 定義済みシンボル + 変数シンボル を扱う SymbolTable

役割:
    - シンボル名 → 数値アドレス の対応を保存する
    - 変数シンボルには RAMアドレス 16 から順に割り当てる
"""

class SymbolTable:
    def __init__(self):
        # TODO: 内部 dict と 次に割り当てる変数アドレスを用意
        self._table: dict[str, int] = {}
        self._next_variable_address: int = 16
        
        # TODO: 定義済みシンボルを登録するメソッドを呼ぶ
        self._init_predefined_symbols()
        pass

    def _init_predefined_symbols(self) -> None:
        """
        SP, LCL, ARG, THIS, THAT, R0〜R15, SCREEN, KBD などを登録する
        """

        self._table["SP"] = 0
        self._table["LCL"] = 1
        self._table["ARG"] = 2
        self._table["THIS"] = 3
        self._table["THAT"] = 4
        
        for i in range(16):  # R◯で指定する場合のエイリアス
            self._table[f"R{i}"] = i

        self._table["SCREEN"] = 16384
        self._table["KBD"]    = 24576


    def add_entry(self, symbol: str, address: int) -> None:
        """
        シンボル symbol をアドレス address で登録する
        """
        # TODO: symbolの場所を dict に登録する
        self._table[symbol] = address
        pass

    def contains(self, symbol: str) -> bool:
        """
        シンボル symbol が登録済みなら True
        """
        return (symbol in self._table)

    def get_address(self, symbol: str) -> int:
        """
        シンボル symbol に対応するアドレスを返す
        （存在しない場合の扱いは Step5 で拡張） → add_variableで検証してから呼び出す
        """
        return self._table[symbol]


    def add_variable(self, symbol: str) -> int:
        """
        変数シンボル symbol に、新しい RAM アドレスを割り当てて返す。
        すでに存在する場合は既存のアドレスを返す。
        """
        if self.contains(symbol):  # シンボルが定義済みなら
            return self.get_address(symbol)

        addr = self._next_variable_address  # 未定義なら追加してインクリメント
        self._table[symbol] = addr
        self._next_variable_address += 1
        return addr  # 定義したものを返す
        


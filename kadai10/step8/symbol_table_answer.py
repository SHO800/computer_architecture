"""
Step8: SymbolTableの実装（解答版）
"""


class SymbolTable:
    def __init__(self):
        self.class_table = {}  # static, field 用
        self.subroutine_table = {}  # arg, var 用
        self.counts = {
            "static": 0,
            "field": 0,
            "arg": 0,
            "var": 0
        }

    def startSubroutine(self):
        """サブルーチンスコープを開始（arg, var をクリア）"""
        self.subroutine_table = {}
        self.counts["arg"] = 0
        self.counts["var"] = 0

    def define(self, name: str, type: str, kind: str):
        """変数を定義"""
        index = self.counts[kind]
        if kind in ["static", "field"]:
            self.class_table[name] = (type, kind, index)
        else:
            self.subroutine_table[name] = (type, kind, index)
        self.counts[kind] += 1

    def varCount(self, kind: str) -> int:
        """指定された種類の変数の数を返す"""
        return self.counts[kind]

    def kindOf(self, name: str) -> str:
        """変数の種類を返す"""
        if name in self.subroutine_table:
            return self.subroutine_table[name][1]
        if name in self.class_table:
            return self.class_table[name][1]
        return None

    def typeOf(self, name: str) -> str:
        """変数の型を返す"""
        if name in self.subroutine_table:
            return self.subroutine_table[name][0]
        if name in self.class_table:
            return self.class_table[name][0]
        return None

    def indexOf(self, name: str) -> int:
        """変数のインデックスを返す"""
        if name in self.subroutine_table:
            return self.subroutine_table[name][2]
        if name in self.class_table:
            return self.class_table[name][2]
        return -1


"""
Step8: SymbolTableの実装
変数の情報（種類、型、インデックス）を管理するクラス
"""


class SymbolTable:
    def __init__(self):
        """
        SymbolTableを初期化する
        """
        # TODO: シンボルテーブルとカウンタを初期化
        # ヒント:
        self.class_table = {}  # static, field 用（辞書: {name: (type, kind, index)}）
        self.subroutine_table = {}  # arg, var 用（辞書: {name: (type, kind, index)}）
        self.counts = {"static": 0, "field": 0, "arg": 0, "var": 0}  # 各種類の変数の数

    def startSubroutine(self):
        """
        サブルーチンスコープを開始（arg, var をクリア）
        """
        # TODO: サブルーチンスコープをクリア
        # ヒント:
        #   self.subroutine_table = {}  # arg, var をクリア
        #   self.counts["arg"] = 0  # arg のカウンタをリセット
        #   self.counts["var"] = 0  # var のカウンタをリセット
        pass

    def define(self, name: str, type: str, kind: str):
        """
        変数を定義
        
        Args:
            name: 変数名
            type: 変数の型
            kind: 変数の種類（static, field, arg, var）
        """
        # TODO:
        # 1. 現在のインデックスを取得
        #    ヒント: index = self.counts[kind]
        
        # 2. 適切なテーブルに追加
        #    ヒント:
        #       if kind in ["static", "field"]:
        #           self.class_table[name] = (type, kind, index)
        #       else:  # arg, var
        #           self.subroutine_table[name] = (type, kind, index)
        
        # 3. カウンタを増やす
        #    ヒント: self.counts[kind] += 1
        pass

    def varCount(self, kind: str) -> int:
        """
        指定された種類の変数の数を返す
        
        Args:
            kind: 変数の種類
            
        Returns:
            変数の数
        """
        # TODO: self.counts[kind] を返す
        # ヒント: return self.counts[kind]
        pass

    def kindOf(self, name: str) -> str:
        """
        変数の種類を返す
        
        Args:
            name: 変数名
            
        Returns:
            変数の種類（static, field, arg, var, None）
        """
        # TODO:
        # 1. サブルーチンスコープから検索
        #    ヒント:
        #       if name in self.subroutine_table:
        #           return self.subroutine_table[name][1]  # (type, kind, index) の kind
        
        # 2. クラススコープから検索
        #    ヒント:
        #       if name in self.class_table:
        #           return self.class_table[name][1]
        
        # 3. 見つからなければ None を返す
        #    ヒント: return None
        pass

    def typeOf(self, name: str) -> str:
        """
        変数の型を返す
        
        Args:
            name: 変数名
            
        Returns:
            変数の型
        """
        # TODO: kindOf() と同様に検索して型を返す
        # ヒント:
        #   if name in self.subroutine_table:
        #       return self.subroutine_table[name][0]  # (type, kind, index) の type
        #   if name in self.class_table:
        #       return self.class_table[name][0]
        #   return None
        pass

    def indexOf(self, name: str) -> int:
        """
        変数のインデックスを返す
        
        Args:
            name: 変数名
            
        Returns:
            変数のインデックス（見つからなければ -1）
        """
        # TODO: kindOf() と同様に検索してインデックスを返す
        # ヒント:
        #   if name in self.subroutine_table:
        #       return self.subroutine_table[name][2]  # (type, kind, index) の index
        #   if name in self.class_table:
        #       return self.class_table[name][2]
        #   return -1
        pass


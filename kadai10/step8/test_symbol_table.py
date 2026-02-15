# test_symbol_table.py
from symbol_table_answer import SymbolTable  

def main():
    st = SymbolTable()

    # クラススコープ（static/field）
    st.define("count", "int", "static")     # static 0
    st.define("x", "int", "field")          # field 0
    st.define("y", "int", "field")          # field 1

    print("=== class scope ===")
    print("count:", st.kindOf("count"), st.typeOf("count"), st.indexOf("count"))
    print("x:", st.kindOf("x"), st.typeOf("x"), st.indexOf("x"))
    print("y:", st.kindOf("y"), st.typeOf("y"), st.indexOf("y"))
    print("field count:", st.varCount("field"))

    # サブルーチンスコープ開始（arg/var をリセット）
    st.startSubroutine()
    st.define("a", "int", "arg")            # arg 0
    st.define("b", "boolean", "arg")        # arg 1
    st.define("temp", "int", "var")         # var 0

    print("\n=== subroutine scope ===")
    print("a:", st.kindOf("a"), st.typeOf("a"), st.indexOf("a"))
    print("b:", st.kindOf("b"), st.typeOf("b"), st.indexOf("b"))
    print("temp:", st.kindOf("temp"), st.typeOf("temp"), st.indexOf("temp"))
    print("arg count:", st.varCount("arg"), "var count:", st.varCount("var"))

    # スコープ優先（内側が勝つ）を体感：同名xをargで定義
    st.define("x", "int", "arg")            # ここで x は arg 扱いになる
    print("\n=== shadowing ===")
    print("x (サブルーチンスコープ優先):", st.kindOf("x"), st.typeOf("x"), st.indexOf("x"))
    print("(field x とは別物として扱われるのがポイント)")
    
    # クラススコープの変数を直接取得する方法
    # if "x" in st.class_table:
    #     class_x_type, class_x_kind, class_x_index = st.class_table["x"]
    #     print("x (クラススコープ):", class_x_kind, class_x_type, class_x_index)
    #     print("(クラススコープの変数は st.class_table に直接アクセスして取得可能)")
    
    print("arg count:", st.varCount("arg"), "var count:", st.varCount("var"))
    print("end of test.")

if __name__ == "__main__":
    main()

"""
code_skeleton.py
Step3: Hackアセンブラ用 Code モジュール（ニーモニック→ビット列）

役割:
    - C命令の各フィールド (dest, comp, jump) を
      対応するビット列 (文字列) に変換する

仕様:
    - dest(mnemonic) -> "000" など3ビット
    - comp(mnemonic) -> "0101010" など7ビット
    - jump(mnemonic) -> "000" など3ビット
"""

# 授業では、黒板 or プリントで表を見ながら
# 少しずつこの dict を埋めていく想定

DEST_TABLE = {
    "": "000",  # 何も指定されていないとき
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111",
}

COMP_TABLE = {
    # a=0 系
    "0":   "0101010",
    "1":   "0111111",
    "-1":  "0111010",
    "D":   "0001100",
    "A":   "0110000",
    "!D":  "0001101",
    "!A":  "0110001",
    "-D":  "0001111",
    "-A":  "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",

    # a=1 系 (M を使うもの)
    "M":   "1110000",
    "!M":  "1110001",
    "-M":  "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101",
}

JUMP_TABLE = {
    "":   "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}

def dest(mnemonic: str) -> str:
    # TODO: dict から取り出し、なければ "000"
    return DEST_TABLE.get(mnemonic, "000")

def comp(mnemonic: str) -> str:
    # TODO: dict から取り出し、なければエラーにするのもあり
    # 省略不可なのでエラー送出
    try:
        return COMP_TABLE[mnemonic]
    except KeyError:
        raise ValueError(f"Unknown comp mnemonic: {mnemonic!r}")

def jump(mnemonic: str) -> str:
    # TODO: dict から取り出し、なければ "000"
    return JUMP_TABLE.get(mnemonic, "000")



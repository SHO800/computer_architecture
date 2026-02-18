"""
Step3: 字句解析の完成（文字列定数の処理）
文字列定数の処理を追加して字句解析器を完成させる
"""

import sys
import os
from pathlib import Path
# step1のモジュールをインポートできるようにパスを追加
step1_dir = Path(__file__).parent.parent / "step2"
sys.path.insert(0, str(step1_dir))
from jack_tokenizer_step2_skeleton import JackTokenizerStep2, write_tokens_xml, KEYWORDS, SYMBOLS


class JackTokenizerStep3(JackTokenizerStep2):
    def _tokenize(self, text: str):
        """
        ソースコード文字列をトークン列に分割する（文字列定数処理を含む）
        """
        text = self._remove_comments(text)
        tokens = []
        i = 0
        n = len(text)

        while i < n:
            c = text[i]

            # 空白はスキップ
            if c.isspace():
                i += 1
                continue

            # TODO: 文字列定数 "...." の処理
            if c == '"':
                j = i + 1  # 開始の '"' をスキップ
                while j < n and text[j] != '"':
                    # エスケープシーケンスを処理（\" や \\）
                    if text[j] == '\\' and j + 1 < n:
                        j += 2  # エスケープ文字をスキップ
                    else:
                        j += 1
                if j >= n:
                    raise ValueError("Unterminated string constant")
                val = text[i+1:j]  # 開始と終了の '"' を除く
                # エスケープシーケンスの処理
                val = val.replace('\\"', '"').replace('\\\\', '\\')
                tokens.append(("STRING_CONST", val))
                i = j + 1  # 終了の '"' もスキップ
                continue

            # 記号
            if c in SYMBOLS:
                tokens.append(("SYMBOL", c))
                i += 1
                continue

            # 整数定数
            if c.isdigit():
                j = i
                while j < n and text[j].isdigit():
                    j += 1
                val = int(text[i:j])
                tokens.append(("INT_CONST", val))
                i = j
                continue

            # キーワード or 識別子
            if c.isalpha() or c == "_":
                j = i
                while j < n and (text[j].isalnum() or text[j] == "_"):
                    j += 1
                word = text[i:j]
                if word in KEYWORDS:
                    tokens.append(("KEYWORD", word))
                else:
                    tokens.append(("IDENTIFIER", word))
                i = j
                continue

            raise ValueError(f"Unexpected character {c!r} at position {i}")

        return tokens


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python jack_tokenizer_step3_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", "T.xml")

    tokenizer = JackTokenizerStep3(input_path)
    write_tokens_xml(tokenizer, output_path)
    print(f"出力しました: {output_path}")

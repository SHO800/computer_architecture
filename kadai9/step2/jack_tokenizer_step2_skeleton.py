"""
Step2: 字句解析の完成（コメント処理の追加）
コメント処理を追加して字句解析器を完成させる
"""

import sys
import os
from pathlib import Path
# step1のモジュールをインポートできるようにパスを追加
step1_dir = Path(__file__).parent.parent / "step1"
sys.path.insert(0, str(step1_dir))
from jack_tokenizer_skeleton  import KEYWORDS, SYMBOLS, JackTokenizer, write_tokens_xml


class JackTokenizerStep2(JackTokenizer):
    def _remove_comments(self, text: str) -> str:
        """
        // や /* ... */ のコメントを削除する
        
        Args:
            text: ソースコード文字列
            
        Returns:
            コメントを削除した文字列
        """
        import re
        # TODO: 1. 文字列リテラルを一時的に保護（コメント記号を誤って削除しないため）
        string_placeholders = []
        def replace_string(match):
            placeholder = f"__STRING_PLACEHOLDER_{len(string_placeholders)}__"
            string_placeholders.append(match.group(0))
            return placeholder
        
        # TODO: 2. 文字列リテラルを保護（エスケープされたダブルクォートも考慮）
        text = re.sub(r'"(?:[^"\\]|\\.)*"', replace_string, text)
        
        # TODO: 3. /* ... */ ブロックコメントを削除（複数行対応）
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        # ヒント: re.S フラグは . を改行にもマッチさせる
        
        # TODO: 4. // 行コメントを削除（行末まで）
        text = re.sub(r"//.*", "", text)
        
        # TODO: 5. 文字列リテラルを元に戻す
        for i, original in enumerate(string_placeholders):
            text = text.replace(f"__STRING_PLACEHOLDER_{i}__", original)
        
        return text

    def _tokenize(self, text: str):
        """
        ソースコード文字列をトークン列に分割する（コメント処理を含む）
        """
        # TODO: コメントを削除してからトークン化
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

            # TODO: 文字列定数 "...." の処理（Step3で実装）
            if c == '"':
                j = i + 1
                while j < n and text[j] != '"':
                    if text[j] == '\\' and j + 1 < n:
                        j += 2  # エスケープシーケンスをスキップ
                    else:
                        j += 1
                if j >= n:
                    raise ValueError(f"Unterminated string constant at position {i}")
                val = text[i+1:j]
                # エスケープシーケンスの処理
                val = val.replace('\\"', '"').replace('\\\\', '\\')
                tokens.append(("STRING_CONST", val))
                i = j + 1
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

            # ここに来たら不正な文字
            raise ValueError(f"Unexpected character {c!r} at position {i}")

        return tokens


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python jack_tokenizer_step2_skeleton.py Prog.jack")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = input_path.replace(".jack", "T.xml")

    tokenizer = JackTokenizerStep2(input_path)
    write_tokens_xml(tokenizer, output_path)
    print(f"出力しました: {output_path}")

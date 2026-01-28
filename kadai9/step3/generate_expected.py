"""
Step3の正解ファイルを生成するスクリプト
"""

import sys
import os
from pathlib import Path

# step1とstep2のモジュールをインポートできるようにパスを追加
step1_dir = Path(__file__).parent.parent / "step1"
step2_dir = Path(__file__).parent.parent / "step2"
sys.path.insert(0, str(step1_dir))
sys.path.insert(0, str(step2_dir))

# step1のモジュールを直接インポート
from jack_tokenizer_answer import KEYWORDS, SYMBOLS, JackTokenizer, write_tokens_xml
import re

# step2のクラスを再定義
class JackTokenizerStep2(JackTokenizer):
    def _remove_comments(self, text: str) -> str:
        """// や /* ... */ のコメントを削除する"""
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        text = re.sub(r"//.*", "", text)
        return text

    def _tokenize(self, text: str):
        """ソースコード文字列をトークン列に分割する（コメント処理を含む）"""
        text = self._remove_comments(text)
        return super()._tokenize(text)

class JackTokenizerStep3(JackTokenizerStep2):
    def _tokenize(self, text: str):
        """ソースコード文字列をトークン列に分割する（文字列定数処理を含む）"""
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

            # 文字列定数 "...."
            if c == '"':
                j = i + 1
                while j < n and text[j] != '"':
                    if text[j] == '\\' and j + 1 < n:
                        j += 2  # エスケープシーケンスをスキップ
                    else:
                        j += 1
                if j >= n:
                    raise ValueError("Unterminated string constant")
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

            raise ValueError(f"Unexpected character {c!r} at position {i}")

        return tokens

if __name__ == "__main__":
    step_dir = Path(__file__).parent
    input_path = step_dir / "test.jack"
    output_path = step_dir / "testT.xml"
    expected_path = step_dir / "testT.xml.expected"
    
    tokenizer = JackTokenizerStep3(str(input_path))
    write_tokens_xml(tokenizer, str(output_path))
    
    # testT.xmlをtestT.xml.expectedにコピー
    import shutil
    shutil.copy(output_path, expected_path)
    print(f"生成しました: {expected_path}")

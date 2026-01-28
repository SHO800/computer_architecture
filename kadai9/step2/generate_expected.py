"""
Step2の正解ファイルを生成するスクリプト
"""

import sys
import os
from pathlib import Path

# step1のモジュールをインポートできるようにパスを追加
step1_dir = Path(__file__).parent.parent / "step1"
sys.path.insert(0, str(step1_dir))

from jack_tokenizer_answer import KEYWORDS, SYMBOLS, JackTokenizer, write_tokens_xml
import re

class JackTokenizerStep2(JackTokenizer):
    def _remove_comments(self, text: str) -> str:
        """// や /* ... */ のコメントを削除する"""
        # /* ... */ (複数行対応)
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        # // ～ 行末
        text = re.sub(r"//.*", "", text)
        return text

    def _tokenize(self, text: str):
        """ソースコード文字列をトークン列に分割する（コメント処理を含む）"""
        text = self._remove_comments(text)
        return super()._tokenize(text)

if __name__ == "__main__":
    step_dir = Path(__file__).parent
    input_path = step_dir / "test.jack"
    output_path = step_dir / "testT.xml"
    expected_path = step_dir / "testT.xml.expected"
    
    tokenizer = JackTokenizerStep2(str(input_path))
    write_tokens_xml(tokenizer, str(output_path))
    
    # testT.xmlをtestT.xml.expectedにコピー
    import shutil
    shutil.copy(output_path, expected_path)
    print(f"生成しました: {expected_path}")

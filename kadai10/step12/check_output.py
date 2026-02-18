"""
Step12: 出力結果の確認スクリプト
"""

import sys
from pathlib import Path

def compare_files(file1: Path, file2: Path) -> bool:
    """2つのファイルを比較する"""
    try:
        with open(file1, "r", encoding="utf-8") as f1:
            content1 = f1.read()
        with open(file2, "r", encoding="utf-8") as f2:
            content2 = f2.read()
        
        # 行末の空白を正規化
        lines1 = [line.rstrip() for line in content1.splitlines()]
        lines2 = [line.rstrip() for line in content2.splitlines()]
        
        if lines1 != lines2:
            print(f"[ERROR] ファイルが一致しません")
            print(f"生成されたファイル: {file1}")
            print(f"期待されるファイル: {file2}")
            
            # 最初の不一致箇所を表示
            for i, (l1, l2) in enumerate(zip(lines1, lines2), 1):
                if l1 != l2:
                    print(f"\n行 {i} で不一致:")
                    print(f"  生成: {l1}")
                    print(f"  期待: {l2}")
                    break
            
            if len(lines1) != len(lines2):
                print(f"\n行数が異なります: {len(lines1)} vs {len(lines2)}")
            
            return False
        else:
            print(f"[OK] ファイルが一致しました")
            return True
    except FileNotFoundError as e:
        print(f"[ERROR] ファイルが見つかりません: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] エラーが発生しました: {e}")
        return False

def main():
    current_dir = Path(__file__).parent
    output_file = current_dir / "test.vm"
    expected_file = current_dir / "test.vm.expected"
    
    if not output_file.exists():
        print(f"[ERROR] 出力ファイルが見つかりません: {output_file}")
        print("   まず、compilation_engine_vm_step12_skeleton.py を実行してください")
        sys.exit(1)
    
    if not expected_file.exists():
        print(f"[WARNING] 正解ファイルが見つかりません: {expected_file}")
        print("   正解ファイルを作成してください")
        sys.exit(1)
    
    if compare_files(output_file, expected_file):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()

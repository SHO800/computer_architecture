"""
Step10: 出力結果の確認スクリプト
生成されたSys.asmと正解ファイルSys.asm.expectedを比較します
"""

import sys
from pathlib import Path

def compare_files(file1: Path, file2: Path) -> bool:
    """2つのファイルを比較して、同じかどうかを返す"""
    try:
        content1 = file1.read_text(encoding="utf-8").strip()
        content2 = file2.read_text(encoding="utf-8").strip()
        
        # 行末の空白を正規化して比較
        lines1 = [line.rstrip() for line in content1.splitlines()]
        lines2 = [line.rstrip() for line in content2.splitlines()]
        
        if lines1 != lines2:
            print(f"❌ ファイルが一致しません")
            print(f"\n生成されたファイル: {file1}")
            print(f"正解ファイル: {file2}")
            print(f"\n差分:")
            print(f"生成ファイルの行数: {len(lines1)}")
            print(f"正解ファイルの行数: {len(lines2)}")
            
            # 最初の不一致箇所を表示
            max_len = max(len(lines1), len(lines2))
            for i in range(max_len):
                line1 = lines1[i] if i < len(lines1) else "(行なし)"
                line2 = lines2[i] if i < len(lines2) else "(行なし)"
                if line1 != line2:
                    print(f"\n行 {i+1}:")
                    print(f"  生成: {line1}")
                    print(f"  正解: {line2}")
                    # 最初の5つの不一致のみ表示
                    if i > 0 and (i - 1) % 5 == 0:
                        print("  ...")
                        break
            return False
        else:
            print(f"✅ ファイルが一致しました！")
            return True
    except FileNotFoundError as e:
        print(f"❌ エラー: ファイルが見つかりません: {e}")
        return False
    except Exception as e:
        print(f"❌ エラー: {e}")
        return False

def main():
    current_dir = Path(__file__).parent
    output_file = current_dir / "Sys.asm"
    expected_file = current_dir / "Sys.asm.expected"
    
    if not output_file.exists():
        print(f"❌ 出力ファイルが見つかりません: {output_file}")
        print("   まず、python vm_step10_skeleton.py Sys.vm Main.vm を実行してください")
        sys.exit(1)
    
    if not expected_file.exists():
        print(f"❌ 正解ファイルが見つかりません: {expected_file}")
        sys.exit(1)
    
    print(f"比較中: {output_file} vs {expected_file}")
    if compare_files(output_file, expected_file):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()


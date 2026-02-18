"""
Step15: 総合テスト（解答版）
"""

import sys
import subprocess
from pathlib import Path


class CompilerTest:
    def __init__(self):
        self.test_cases = [
            "ConvertToBin",
            "Square",
            "Average",
            "Pong",
            "ComplexArrays"
        ]
        # step15のディレクトリを基準にする
        self.base_dir = Path(__file__).parent

    def runTests(self):
        """テストケースを実行する"""
        for test in self.test_cases:
            print(f"Testing {test}...")
            test_dir = self.base_dir / test
            
            if not test_dir.exists() or not test_dir.is_dir():
                print(f"  [ERROR] {test} directory not found")
                continue

            # ディレクトリ内のすべての.jackファイルをコンパイル
            jack_files = list(test_dir.glob("*.jack"))
            if not jack_files:
                print(f"  [ERROR] No .jack files found in {test}")
                continue

            success = True
            for jack_file in jack_files:
                try:
                    # コンパイル
                    vm_file = self.compileJackFile(jack_file)
                    print(f"  [OK] Compiled {jack_file.name}")
                    
                    # 期待されるVMファイルと比較
                    expected_file = vm_file.with_suffix(".vm.expected")
                    if expected_file.exists():
                        if self.compareVMFiles(vm_file, expected_file):
                            print(f"  [OK] {vm_file.name} matches expected")
                        else:
                            print(f"  [ERROR] {vm_file.name} does not match expected")
                            success = False
                    else:
                        print(f"  [WARNING] Expected file not found: {expected_file.name}")
                except Exception as e:
                    print(f"  [ERROR] Failed to compile {jack_file.name}: {e}")
                    success = False

            if success:
                print(f"  [OK] {test} passed")
            else:
                print(f"  [ERROR] {test} failed")

    def compileJackFile(self, jack_file: Path) -> Path:
        """Jackファイルをコンパイルする"""
        vm_file = jack_file.with_suffix(".vm")
        
        # コンパイラを実行（Step12のコンパイラを使用）
        try:
            # モジュールパスの設定
            parent_dir = self.base_dir.parent
            if str(parent_dir) not in sys.path:
                sys.path.insert(0, str(parent_dir))
            
            from step12.compilation_engine_vm_step12_skeleton import CompilationEngineVMStep12
            engine = CompilationEngineVMStep12(str(jack_file), str(vm_file))
        except Exception as e:
            raise Exception(f"Compilation error: {e}")

        return vm_file

    def compareVMFiles(self, actual: Path, expected: Path) -> bool:
        """VMファイルを比較する"""
        def normalize_line(line: str) -> str:
            # コメントを削除
            if "//" in line:
                line = line.split("//", 1)[0]
            return line.strip()

        with open(actual, "r", encoding="utf-8") as f:
            actual_lines = [normalize_line(line) for line in f if normalize_line(line)]

        with open(expected, "r", encoding="utf-8") as f:
            expected_lines = [normalize_line(line) for line in f if normalize_line(line)]

        return actual_lines == expected_lines


if __name__ == "__main__":
    tester = CompilerTest()
    result_file = tester.base_dir / "test_results.txt"
    with open(result_file, "w", encoding="utf-8") as f:
        old_stdout = sys.stdout
        sys.stdout = f
        try:
            tester.runTests()
        finally:
            sys.stdout = old_stdout
    print(f"結果を {result_file} に書き込みました")


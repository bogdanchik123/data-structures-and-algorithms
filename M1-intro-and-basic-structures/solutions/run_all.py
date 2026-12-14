"""Run all eight laboratory self-check suites. Execute from repository root."""
from pathlib import Path
import importlib.util
ROOT=Path(__file__).resolve().parents[2]
MODULES=[
("M1-intro-and-basic-structures/solutions/lab01_complexity.py","lab01"),
("M1-intro-and-basic-structures/solutions/lab02_recursion_structures.py","lab02"),
("M2-sorting/solutions/lab03_simple_sorts_quicksort.py","lab03"),
("M2-sorting/solutions/lab04_merge_count_radix_heap.py","lab04"),
("M3-trees/solutions/lab05_bst.py","lab05"),
("M4-search-and-hashing/solutions/lab06_search.py","lab06"),
("M4-search-and-hashing/solutions/lab07_substring_search.py","lab07"),
("M4-search-and-hashing/solutions/lab08_hash_table.py","lab08"),
]
def main():
    failed=[]
    for rel,name in MODULES:
        spec=importlib.util.spec_from_file_location(name,ROOT/rel)
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        try:
            result=mod.self_check()
            print(f"[PASS] {name}: {result}")
        except Exception as exc:
            failed.append((name,repr(exc)));print(f"[FAIL] {name}: {exc}")
    if failed:raise SystemExit(f"{len(failed)} lab(s) failed: {failed}")
    print("All 8 laboratory self-check suites passed. Variant=10, seed=40.")
if __name__=="__main__":main()

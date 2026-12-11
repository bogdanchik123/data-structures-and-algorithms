'''Variant 10 benchmark entry point for Labs 01-08. Run from repository root.'''
from pathlib import Path
import importlib.util, json, statistics, time, random
ROOT=Path(__file__).resolve().parents[2]
SEED=40
REPEATS=5
MODULES={
 'lab01':'M1-intro-and-basic-structures/solutions/lab01_complexity.py',
 'lab02':'M1-intro-and-basic-structures/solutions/lab02_recursion_structures.py',
 'lab03':'M2-sorting/solutions/lab03_simple_sorts_quicksort.py',
 'lab04':'M2-sorting/solutions/lab04_merge_count_radix_heap.py',
 'lab05':'M3-trees/solutions/lab05_bst.py',
 'lab06':'M4-search-and-hashing/solutions/lab06_search.py',
 'lab07':'M4-search-and-hashing/solutions/lab07_substring_search.py',
 'lab08':'M4-search-and-hashing/solutions/lab08_hash_table.py'}
def load(path,name):
 spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def median(fn):
 fn(); values=[]
 for _ in range(REPEATS):
  t=time.perf_counter();fn();values.append(time.perf_counter()-t)
 return statistics.median(values)
def main():
 report={'variant':10,'seed':SEED,'repeats':REPEATS,'results':{}}
 for name,path in MODULES.items():
  m=load(path,name);report['results'][name]={'self_check':m.self_check()}
 # Representative timing series. Detailed experiment dimensions and methodology are in each report.
 m=load(MODULES['lab01'],'lab01');series=[]
 for n in (1000,3000,10000,30000,100000):
  a=[random.Random(SEED+n+i).randrange(-100000,100001) for i in range(n)]
  series.append({'n':n,'sum_max_seconds':median(lambda a=a:(m.array_sum(a),m.array_max(a)))})
 report['results']['lab01']['linear_series']=series
 m=load(MODULES['lab03'],'lab03');series=[]
 for n in (100,300,1000,3000,5000):
  a=[random.Random(SEED+n+i).randrange(100000) for i in range(n)]
  series.append({'n':n,'quicksort_seconds':median(lambda a=a:m.quick_sort(a))})
 report['results']['lab03']['quicksort_series']=series
 out=ROOT/'variant-10-results';out.mkdir(exist_ok=True)
 (out/'benchmark_summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 print('Benchmark and self-check summary written to',out)
if __name__=='__main__':main()

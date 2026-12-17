import csv
from collections import Counter
from pathlib import Path
from itertools import product
import pytest
from rapidfuzz.distance import Levenshtein as RF
from backtracking.subset_sum import backtrack_plain, backtrack_pruned
from editdist.algorithms import align, myers_bitparallel, banded, banded_doubling


@pytest.mark.parametrize("w,t", [([],0),([2,2,2],3),([2,2,2],2),([2,7,5,3,4],10),([1,2],0),([4,1],12)])
def test_subsets(w,t):
    expected = sorted(x for x in product([0,1], repeat=len(w)) if sum(a*b for a,b in zip(w,x))==t)
    for stats in (backtrack_plain(w,t),backtrack_pruned(w,t),backtrack_pruned(w,t,descending=False)):
        assert sorted(stats.solutions)==expected


@pytest.mark.parametrize("a,b", [("",""),("x"*301,"a"),("","xyz"),("ab"*32,"ab"*32)])
def test_limits(a,b):
    d = RF.distance(a,b)
    for x,y in [(a,b),(b,a)]:
        assert d == banded_doubling(x,y) == banded(x,y,d) == myers_bitparallel(x,y)
        if d:
            assert banded(x,y,d-1) is None


def test_corpus():
    with (Path(__file__).parents[1]/"data/hypotheses.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows)==len(set(r["id"] for r in rows))==2620
    assert sum(len(r["ref"].split()) for r in rows)==53027
    assert sum(len(r["ref"]) for r in rows)==280687
    speakers = Counter()
    changes = Counter()
    for r in rows:
        a = r["ref"].split()
        errors = []
        for key in ("hyp_tiny","hyp_base"):
            b = r[key].split()
            errors.append(RF.distance(a,b))
        change = errors[0]-errors[1]
        speakers[r["speaker"]] += change
        changes[(change>0)-(change<0)] += 1
    assert changes=={1:616,0:1793,-1:211}
    assert len(speakers)==40 and sum(v>0 for v in speakers.values())==36
    for key,counts,chars in [("hyp_tiny",(2216,378,403),6141),("hyp_base",(1608,383,271),4720)]:
        total = Counter()
        cer = 0
        for row in rows:
            a,b = row["ref"],row[key]
            op = align(a.split(),b.split())
            assert op.distance==RF.distance(a.split(),b.split())
            total.update(op.counts)
            d = myers_bitparallel(a,b)
            assert d==RF.distance(a,b)
            cer += d
        assert tuple(total[k] for k in "SDI")==counts and cer==chars

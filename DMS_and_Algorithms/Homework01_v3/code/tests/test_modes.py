import json
import sys
import pytest
from experiments import run_all as exp


@pytest.mark.parametrize("mode",["data","mode","machine"])
def test_reject_mixed_results(tmp_path,monkeypatch,mode):
    import hashlib
    previous = dict(machine=exp.machine_info(),quick=False,
                    sha256_lf=hashlib.sha256(exp.DATA.read_bytes().replace(b"\r\n",b"\n")).hexdigest())
    previous[dict(data="sha256_lf",mode="quick",machine="machine")[mode]] = "different"
    path = tmp_path/"summary.json"
    before = json.dumps(previous)
    path.write_text(before)
    for key in ("RES","TAB","FIG"):
        monkeypatch.setattr(exp,key,tmp_path)
    monkeypatch.setattr(sys,"argv",["run_all","--only","B2"])
    with pytest.raises(SystemExit) as err:
        exp.main()
    assert err.value.code==2
    assert path.read_text()==before

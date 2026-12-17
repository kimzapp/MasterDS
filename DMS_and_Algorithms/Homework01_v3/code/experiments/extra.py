"""So sánh ghép cặp trên cùng dữ liệu."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from rapidfuzz.distance import Levenshtein as RF


def paired(df, res, tab):
    ref = df.ref.str.split()
    scores = pd.DataFrame(dict(speaker=df.speaker, words=ref.str.len()))
    joined = []
    for model in ("tiny", "base"):
        hyp = df["hyp_"+model].str.split()
        scores[model] = [RF.distance(a,b) for a,b in zip(ref,hyp)]
        joined.append(RF.distance(" ".join(df.ref).split(), " ".join(df["hyp_"+model]).split()))
    scores.assign(id=df.id).to_csv(res/"paired.csv",index=False)
    sp = scores.groupby("speaker").sum()
    sp.to_csv(res/"speakers.csv")
    delta = sp.tiny-sp.base
    draws = np.random.default_rng(2026).integers(len(sp),size=(10000,len(sp)))
    diff = 100*delta.to_numpy()[draws].sum(axis=1)/sp.words.to_numpy()[draws].sum(axis=1)
    lo,hi = np.percentile(diff,[2.5,97.5])
    d = scores.tiny-scores.base
    (tab/"paired.tex").write_text(
        f"Base ít lỗi hơn ở {sum(d>0)} câu, bằng ở {sum(d==0)} câu và nhiều lỗi hơn ở {sum(d<0)} câu. "
        f"Tổng giảm {d.sum()} lỗi ({100*d.sum()/scores.tiny.sum():.2f}\\% tương đối). "
        f"WER giảm {100*d.sum()/scores.words.sum():.2f} điểm phần trăm "
        f"(khoảng tin cậy 95\\% từ {lo:.2f} đến {hi:.2f} điểm). "
        f"Base cải thiện ở {sum(delta>0)}/{len(sp)} người nói. "
        f"Nếu ghép toàn bộ câu, số lỗi Tiny và Base lần lượt là {joined[0]} và {joined[1]}.",encoding="utf-8")
    fig,ax = plt.subplots(figsize=(5,2.6))
    sp = sp.iloc[np.argsort((sp.tiny/sp.words).values)]
    x = np.arange(1,len(sp)+1)
    ax.vlines(x,100*sp.tiny/sp.words,100*sp.base/sp.words,color="#aaaaaa")
    for model,mark in [("tiny","o"),("base","^")]:
        ax.plot(x,100*sp[model]/sp.words,mark,label=model,ms=4)
    ax.set(xlabel="Người nói (xếp theo WER của Tiny)",ylabel="WER (%)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(tab.parent/"figures/speakers.pdf")
    plt.close(fig)


def bt_table(res,tab):
    bt_detail(res,tab)
    rows = [r"\begin{tabular}{rrrrrr}\toprule",
            r"$n$ & Vét cạn & Cắt (gốc) & Cắt (giảm) & Còn lại & Nghiệm \\ \midrule"]
    stats = []
    for n,g in res.groupby("n"):
        med = g.median()
        rows.append(f"{n} & {med.full_nodes:.0f} & {med.original_nodes:.1f} & {med.pruned_nodes:.1f} & "
                    f"{100*med.pruned_nodes/med.full_nodes:.2f}\\% & {med.n_solutions:g} "+r"\\")
        for key in ("plain_s","original_s","pruned_s","original_nodes","pruned_nodes","n_solutions"):
            if g[key].notna().any():
                stats.append([n,key,*g[key].quantile([.25,.5,.75])])
    rows.append(r"\bottomrule\end{tabular}")
    (tab/"backtracking.tex").write_text("\n".join(rows),encoding="utf-8")
    pd.DataFrame(stats,columns=["n","measure","q1","median","q3"]).to_csv(tab/"bt_stats.csv",index=False)


def bt_detail(res, tab):
    """Mô tả phân bố trên 20 đầu vào, không gộp với số lần lặp trên một đầu vào."""
    n = int(res.n.max())
    g = res[res.n == n]
    def interval(key, scale=1):
        low, mid, high = g[key].quantile([.25,.50,.75])*scale
        return f"{mid:,.2f} [{low:,.2f}, {high:,.2f}]".replace(",", r"\,").replace(r"\, ",", ")
    rows = [r"\begin{tabular}{lrr}\toprule",
            r"Thứ tự & Nút đã thăm & Thời gian (ms) \\ \midrule"]
    for key,label in [("original","Ban đầu"),("pruned","Giảm dần")]:
        rows.append(label+" & "+interval(key+"_nodes")+" & "+interval(key+"_s",1000)+r"\\")
    rows.append(r"\bottomrule\end{tabular}")
    (tab/"bt_detail.tex").write_text("\n".join(rows),encoding="utf8")


def timings(res,tab):
    """Report quartiles from each corpus timing series."""
    import json
    observations = json.loads((res/"E0_times.json").read_text())
    records = []
    for row in observations:
        q = np.percentile(row["times"],[25,50,75])
        records.append([row["model"],row["algo"],row["level"],*q])
    pd.DataFrame(records,columns=["model","algo","level","q1","median","q3"]).to_csv(res/"corpus_quantiles.csv",index=False)

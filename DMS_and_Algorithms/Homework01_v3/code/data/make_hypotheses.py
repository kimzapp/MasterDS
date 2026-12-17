"""Sinh dữ liệu thật cho Bài 3: transcript tham chiếu LibriSpeech test-clean
và giả thuyết của hai mô hình ASR (Whisper-tiny, Whisper-base).

Chạy một lần (cần GPU hoặc kiên nhẫn với CPU), kết quả cache vào
``data/hypotheses.csv``; các bước sau chỉ đọc CSV này.

    python -m data.make_hypotheses --root data/raw/LibriSpeech/test-clean
"""
from __future__ import annotations

import argparse
import csv
from tempfile import TemporaryDirectory
import subprocess
from pathlib import Path

import numpy as np

from editdist.text import normalize as basic_normalize

MODELS = {"tiny": "openai/whisper-tiny.en", "base": "openai/whisper-base.en"}
SR = 16_000


def load_corpus(root: Path) -> list[dict]:
    rows = []
    for trans in sorted(root.glob("*/*/*.trans.txt")):
        for line in trans.read_text().splitlines():
            utt, text = line.split(" ", 1)
            rows.append({
                "id": utt,
                "speaker": utt.split("-")[0],
                "audio": str(trans.parent / f"{utt}.flac"),
                "ref_raw": text,
            })
    return rows


def read_audio(path: str) -> np.ndarray:
    out = subprocess.run(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", path,
         "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        check=True, capture_output=True,
    ).stdout
    return np.frombuffer(out, dtype=np.float32)


def transcribe(rows: list[dict], model_id: str, batch_size: int, device: str) -> list[str]:
    import torch
    from transformers import WhisperForConditionalGeneration, WhisperProcessor

    proc = WhisperProcessor.from_pretrained(model_id)
    model = WhisperForConditionalGeneration.from_pretrained(
        model_id, torch_dtype=torch.float16 if device == "cuda" else torch.float32
    ).to(device).eval()
    hyps: list[str] = []
    for s in range(0, len(rows), batch_size):
        batch = rows[s:s + batch_size]
        audio = [read_audio(r["audio"]) for r in batch]
        feats = proc(audio, sampling_rate=SR, return_tensors="pt").input_features
        feats = feats.to(device, dtype=model.dtype)
        with torch.no_grad():
            ids = model.generate(feats, max_new_tokens=440, num_beams=1)
        hyps.extend(t.strip() for t in proc.batch_decode(ids, skip_special_tokens=True))
        print(f"  {model_id}: {len(hyps)}/{len(rows)}", flush=True)
    return hyps


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("data/raw/LibriSpeech/test-clean"))
    ap.add_argument("--out", type=Path, default=Path("data/hypotheses.csv"))
    ap.add_argument("--batch-size", type=int, default=32)
    ap.add_argument("--device", default=None)
    args = ap.parse_args()

    rows = load_corpus(args.root)
    if not rows:
        ap.error(f"Không tìm thấy bản chép lời trong {args.root}. Kiểm tra --root và cấu trúc thư mục LibriSpeech.")

    import torch
    device = args.device or ("cuda" if torch.cuda.is_available() else "cpu")
    print(f"{len(rows)} câu, thiết bị {device}")
    for short, mid in MODELS.items():
        for r, h in zip(rows, transcribe(rows, mid, args.batch_size, device)):
            r[f"hyp_{short}_raw"] = h

    # Chuẩn hóa văn bản tiếng Anh của Whisper (số, chính tả Anh-Mỹ, viết tắt),
    # sau đó chuẩn hóa cơ bản (chữ thường, bỏ dấu câu) để bảo đảm thống nhất.
    from transformers import WhisperTokenizer
    tok = WhisperTokenizer.from_pretrained(MODELS["tiny"])

    def normalize(text: str) -> str:
        return basic_normalize(tok.normalize(text))

    write_hypotheses(args.out, rows, normalize)
    print(f"Đã ghi {args.out}")


def write_hypotheses(out: Path, rows, normalize) -> None:
    """Chỉ thay CSV sau khi ghi và đóng thành công trên cùng hệ thống tệp."""
    fields = ["id", "speaker", "ref", "hyp_tiny", "hyp_base",
              "ref_raw", "hyp_tiny_raw", "hyp_base_raw"]
    with TemporaryDirectory(dir=out.parent) as tmp:
        staging = Path(tmp) / out.name
        with staging.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            for r in rows:
                w.writerow({
                    "id": r["id"], "speaker": r["speaker"],
                    "ref": normalize(r["ref_raw"]),
                    "hyp_tiny": normalize(r["hyp_tiny_raw"]),
                    "hyp_base": normalize(r["hyp_base_raw"]),
                    "ref_raw": r["ref_raw"],
                    "hyp_tiny_raw": r["hyp_tiny_raw"],
                    "hyp_base_raw": r["hyp_base_raw"],
                })
        staging.replace(out)


if __name__ == "__main__":
    main()

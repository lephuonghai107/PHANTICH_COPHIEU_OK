#!/usr/bin/env python3
"""Lấy gói đầu vào phân tích một mã từ repo vn-equity-report-intelligence.

Repo PHANTICH_COPHIEU_OK giữ chuẩn trình bày đầu ra; thông tin, dữ liệu trích
xuất, brief và giọng văn theo mã nằm ở repo vn-equity-report-intelligence.
Script này clone/cập nhật repo đầu vào vào .cache/ (hoặc dùng thư mục sẵn có),
kiểm tra knowledge/<MÃ>/, tùy chọn chạy pipeline để sinh dữ liệu khi thiếu,
rồi gom thành một gói Markdown đọc một lần: du_lieu_<MÃ>.md.

Ví dụ:
    python scripts/lay_thong_tin_co_phieu.py BCM
    python scripts/lay_thong_tin_co_phieu.py BCM --pipeline
    python scripts/lay_thong_tin_co_phieu.py HPG --sector thep --pipeline
    python scripts/lay_thong_tin_co_phieu.py DHC --intel-dir D:/vn-equity-report-intelligence --no-update

Chỉ dùng thư viện chuẩn. Gói gom ra và .cache/ không commit (xem .gitignore).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST = REPO_ROOT / "intelligence" / "source.json"
DEFAULT_CLONE_URL = "https://github.com/lephuonghai107/vn-equity-report-intelligence.git"
DEFAULT_BRANCH = "main"


def load_manifest() -> dict:
    try:
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception:
        return {}


def run(cmd: list[str], cwd: Path | None = None, env: dict | None = None) -> int:
    print("+", " ".join(cmd), flush=True)
    return subprocess.call(cmd, cwd=str(cwd) if cwd else None, env=env)


def ensure_intel_repo(intel_dir: Path, clone_url: str, branch: str, update: bool) -> bool:
    """Clone nếu chưa có, pull nếu đã là git repo và được phép cập nhật."""
    if (intel_dir / "knowledge").is_dir() or (intel_dir / "src" / "report_intel").is_dir():
        if update and (intel_dir / ".git").exists():
            code = run(["git", "-C", str(intel_dir), "pull", "--ff-only", "origin", branch])
            if code != 0:
                print("CẢNH BÁO: pull repo đầu vào không thành công, dùng bản local hiện có.")
        return True
    if intel_dir.exists() and any(intel_dir.iterdir()):
        print(f"LỖI: {intel_dir} đã tồn tại nhưng không giống repo đầu vào. "
              "Chỉ định --intel-dir khác hoặc xóa thư mục cache.")
        return False
    intel_dir.parent.mkdir(parents=True, exist_ok=True)
    code = run(["git", "clone", "--branch", branch, clone_url, str(intel_dir)])
    if code != 0:
        print("LỖI: clone repo đầu vào thất bại. Kiểm tra mạng/quyền truy cập, "
              f"hoặc clone tay {clone_url} rồi chạy lại với --intel-dir.")
        return False
    return True


def ticker_inputs(intel_dir: Path, ticker: str) -> dict[str, Path | list[Path]]:
    base = intel_dir / "knowledge" / ticker
    return {
        "brief": base / "BRIEF.md",
        "voice": base / "VOICE_PROFILE.md",
        "voice_metrics": base / "voice_metrics.json",
        "reports": sorted((base / "reports").glob("*.json")) if (base / "reports").is_dir() else [],
    }


def missing_parts(inputs: dict) -> list[str]:
    missing = []
    if not inputs["brief"].is_file():
        missing.append("BRIEF.md")
    if not inputs["voice"].is_file():
        missing.append("VOICE_PROFILE.md")
    if not inputs["reports"]:
        missing.append("reports/*.json")
    return missing


def run_pipeline(intel_dir: Path, ticker: str, refresh: bool = False) -> bool:
    """Chạy pipeline repo đầu vào, ưu tiên dùng lại dữ liệu đã có.

    Mục tiêu 10 báo cáo mới nhất/mã: kho đã đủ thì pipeline bỏ qua tải,
    chỉ trích xuất phần mới và sinh lại brief/giọng từ kho. Chỉ khi
    refresh=True mới quét lại nguồn tìm báo cáo mới hơn, và báo cáo đã
    biết vẫn không bị tải lại.
    """
    env = dict(os.environ)
    src = str(intel_dir / "src")
    env["PYTHONPATH"] = src + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    cmd = [sys.executable, "-m", "report_intel.cli", "pipeline",
           "--tickers", ticker, "--max-per-ticker", "10"]
    if refresh:
        cmd.append("--refresh")
    code = run(cmd, cwd=intel_dir, env=env)
    if code != 0:
        print("CẢNH BÁO: pipeline kết thúc với mã lỗi. Kiểm tra log phía trên; "
              "phần dữ liệu đã sinh (nếu có) vẫn được gom vào gói.")
        return False
    return True


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").strip()


def summarize_report(path: Path) -> str:
    """Tóm tắt một JSON trích xuất; schema chi tiết xem docs/DATA_SCHEMA.md của repo đầu vào."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return f"- `{path.name}`: không đọc được JSON ({exc})."
    if not isinstance(data, dict):
        return f"- `{path.name}`: JSON không phải object, đọc trực tiếp file gốc."
    keys = [
        ("date", "Ngày"), ("published_date", "Ngày"), ("report_date", "Ngày"),
        ("title", "Tiêu đề"), ("recommendation", "Khuyến nghị"),
        ("target_price", "Giá mục tiêu"), ("current_price", "Thị giá khi ra báo cáo"),
        ("upside", "Upside ghi nhận"), ("upside_calculated", "Upside tự tính"),
        ("forecasts", "Dự phóng"), ("drivers", "Động lực"), ("risks", "Rủi ro"),
        ("missing_data", "Thiếu dữ kiện"),
    ]
    parts, seen = [], set()
    for key, label in keys:
        if key in data and data[key] not in (None, "", [], {}) and label not in seen:
            seen.add(label)
            value = data[key]
            text = json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else str(value)
            if len(text) > 600:
                text = text[:600] + "…"
            parts.append(f"{label}: {text}")
    if not parts:
        parts.append("không có trường tóm tắt chuẩn, đọc trực tiếp file gốc")
    return f"- `{path.name}` — " + "; ".join(parts)


def index_entries(intel_dir: Path, ticker: str) -> str:
    index_path = intel_dir / "knowledge" / "index.json"
    if not index_path.is_file():
        return "Chưa có `knowledge/index.json` trong repo đầu vào."
    try:
        data = json.loads(index_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return f"Không đọc được `knowledge/index.json` ({exc})."
    rows = data if isinstance(data, list) else data.get("reports", data.get("items", []))
    if not isinstance(rows, list):
        return "Cấu trúc `knowledge/index.json` không phải danh sách, đọc trực tiếp file gốc."
    mine = [r for r in rows if isinstance(r, dict)
            and str(r.get("ticker", "")).upper() == ticker]
    if not mine:
        return f"Chỉ mục toàn kho chưa có mục nào cho mã {ticker}."
    lines = [f"Chỉ mục toàn kho có {len(mine)} mục cho mã {ticker}:"]
    for row in mine[:50]:
        lines.append("- " + json.dumps(row, ensure_ascii=False)[:400])
    return "\n".join(lines)


def build_pack(intel_dir: Path, ticker: str, sector: str | None, inputs: dict) -> str:
    out: list[str] = []
    out.append(f"# Gói đầu vào phân tích {ticker} — lấy từ vn-equity-report-intelligence")
    out.append("")
    out.append(f"Ngày gom: {date.today().isoformat()}. Nguồn: thư mục "
               f"`{intel_dir}` (repo vn-equity-report-intelligence). Gói này là đầu vào "
               "để viết báo cáo theo chuẩn PHANTICH_COPHIEU_OK: giá mục tiêu/khuyến nghị "
               "trích xuất chỉ là khoảng tham chiếu đối soát, không phải quan điểm nhà; "
               "không nêu tên công ty chứng khoán nguồn trên báo cáo xuất bản; trường "
               "trống là chưa đọc được, không bịa số.")
    missing = missing_parts(inputs)
    if missing:
        out.append("")
        out.append(f"**Còn thiếu trong kho đầu vào: {', '.join(missing)}.** "
                   "Chạy lại với `--pipeline` để sinh, hoặc bổ sung từ nguồn gốc "
                   "(báo cáo tài chính, công bố thông tin, mô hình nhà) trước khi kết luận.")
    sections = [
        (f"1. Brief {ticker}", inputs["brief"]),
        (f"2. Giọng văn {ticker}", inputs["voice"]),
        ("3. Giọng văn tổng (toàn watchlist)",
         intel_dir / "knowledge" / "VOICE_PROFILE_TONG.md"),
    ]
    if sector:
        sections.append((f"4. Brief ngành {sector}",
                         intel_dir / "knowledge" / sector / "BRIEF.md"))
        sections.append((f"5. Giọng văn ngành {sector}",
                         intel_dir / "knowledge" / sector / "VOICE_PROFILE.md"))
    for title, path in sections:
        out.append("")
        out.append(f"## {title}")
        out.append("")
        out.append(read_text(path) if path.is_file()
                   else f"Chưa có file `{path.relative_to(intel_dir)}` trong repo đầu vào.")
    out.append("")
    out.append(f"## Dữ liệu trích xuất từng báo cáo {ticker} ({len(inputs['reports'])} báo cáo)")
    out.append("")
    if inputs["reports"]:
        out.extend(summarize_report(p) for p in inputs["reports"])
        out.append("")
        out.append("Chi tiết đầy đủ từng báo cáo: "
                   f"`knowledge/{ticker}/reports/*.json` trong repo đầu vào "
                   "(schema: `docs/DATA_SCHEMA.md` của repo đó).")
    else:
        out.append("Chưa có JSON trích xuất nào cho mã này.")
    out.append("")
    out.append("## Chỉ mục toàn kho (phần của mã)")
    out.append("")
    out.append(index_entries(intel_dir, ticker))
    out.append("")
    out.append("## Bước tiếp theo")
    out.append("")
    out.append("Đối soát khoảng tham chiếu với mô hình nhà, bổ sung thiếu dữ kiện từ "
               "nguồn gốc, viết theo giọng văn trên (prompt "
               "`prompts/03_viet_theo_giong.md` của repo đầu vào), trình bày theo "
               "`docs/CHUAN_CHUNG.md` + `docs/ma-co-phieu/" + ticker + ".md` nếu có, "
               "nghiệm thu bằng `templates/CHECKLIST_BAO_CAO.md`.")
    out.append("")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lấy gói thông tin/dữ liệu/giọng văn một mã từ vn-equity-report-intelligence.")
    parser.add_argument("ticker", help="Mã cổ phiếu, ví dụ BCM, DHC, HPG")
    parser.add_argument("--sector", default=None,
                        help="Mã ngành trong knowledge/ của repo đầu vào, ví dụ ngan-hang, thep")
    parser.add_argument("--pipeline", action="store_true",
                        help="Thiếu dữ liệu thì chạy pipeline repo đầu vào (dùng lại kho đã có, chỉ tải phần còn thiếu)")
    parser.add_argument("--refresh", action="store_true",
                        help="Cùng --pipeline: quét lại nguồn tìm báo cáo mới hơn; mặc định dùng lại dữ liệu đã có")
    parser.add_argument("--intel-dir", default=None,
                        help="Thư mục repo đầu vào sẵn có (mặc định .cache/vn-equity-report-intelligence, "
                             "hoặc biến môi trường VN_EQUITY_INTEL_DIR)")
    parser.add_argument("--no-update", action="store_true",
                        help="Không git pull repo đầu vào, dùng bản local hiện có")
    parser.add_argument("--out", default=None,
                        help="File gói đầu ra (mặc định du_lieu_<MÃ>.md ở gốc repo này)")
    args = parser.parse_args()

    ticker = args.ticker.strip().upper()
    manifest = load_manifest()
    clone_url = manifest.get("clone_url", DEFAULT_CLONE_URL)
    branch = manifest.get("branch", DEFAULT_BRANCH)
    intel_dir = Path(args.intel_dir or os.environ.get("VN_EQUITY_INTEL_DIR")
                     or (REPO_ROOT / manifest.get("cache_dir", ".cache/vn-equity-report-intelligence"))
                     ).expanduser()
    if not intel_dir.is_absolute():
        intel_dir = (REPO_ROOT / intel_dir).resolve()

    if not ensure_intel_repo(intel_dir, clone_url, branch, update=not args.no_update):
        return 1

    inputs = ticker_inputs(intel_dir, ticker)
    missing = missing_parts(inputs)
    if (missing or args.refresh) and args.pipeline:
        reason = (f"còn thiếu {', '.join(missing)}" if missing
                  else "kiểm tra báo cáo mới hơn (--refresh)")
        print(f"Mã {ticker} {reason} — chạy pipeline repo đầu vào "
              "(dùng lại kho đã có, chỉ tải phần còn thiếu/chưa từng có)...")
        run_pipeline(intel_dir, ticker, refresh=args.refresh)
        inputs = ticker_inputs(intel_dir, ticker)
        missing = missing_parts(inputs)
    elif missing:
        print(f"CẢNH BÁO: mã {ticker} còn thiếu {', '.join(missing)} trong kho đầu vào. "
              "Chạy lại với --pipeline để sinh dữ liệu.")

    pack = build_pack(intel_dir, ticker, args.sector, inputs)
    out_path = Path(args.out).expanduser() if args.out else REPO_ROOT / f"du_lieu_{ticker}.md"
    if not out_path.is_absolute():
        out_path = (Path.cwd() / out_path).resolve()
    out_path.write_text(pack, encoding="utf-8")
    print(f"Đã gom gói đầu vào {ticker}: {out_path}")
    print(f"  brief: {'có' if inputs['brief'].is_file() else 'THIẾU'} | "
          f"giọng văn: {'có' if inputs['voice'].is_file() else 'THIẾU'} | "
          f"báo cáo trích xuất: {len(inputs['reports'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

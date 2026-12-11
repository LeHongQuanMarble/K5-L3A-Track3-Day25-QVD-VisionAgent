# PHÂN CÔNG NHÓM 3 NGƯỜI — Lab 25 Vision Agent

> File điều phối nội bộ, đặt ở gốc repo (không đặt trong `submission/` vì thư mục đó chỉ được có đúng 11 mục).
> Điền họ tên thật vào bảng dưới, khớp với `TEAM.md`, `submission/group_info.json` và mục 0 của `submission/report.md`.

| Người | Họ tên | MSSV | Vai trò khai báo |
|---|---|---|---|
| **A** | TODO | TODO | Infra & Sweep Lead + Stress Test |
| **B** | TODO | TODO | Data & Probe Lead |
| **C** | TODO | TODO | Core Pipeline Lead |

Nhóm 3 người: xoá dòng "Stress Test & QA Lead" ở `group_info.json`, `TEAM.md`, `report.md` mục 0. Phần Stress & QA chia cho cả ba như bảng dưới.

---

## 1. Phần bắt buộc

| | **A — Infra + Stress** | **B — Data + Probe** | **C — Core Pipeline** |
|---|---|---|---|
| Hạ tầng | Chạy Colab + ngrok, chia `VLM_BASE_URL`/`VLM_API_KEY`, `ping` | `prepare_images.py`, che PII mọi ảnh, `run_lab.py check` | Chạy `pytest tests/test_public.py`, rà `submission/` đúng 11 mục, xoá `__pycache__` |
| Code | `sweep.find_sweet_spot`; `prompts.DEFENDED_SYSTEM_PROMPT` (Zero-Trust) | `geometry.py`: `iou`, `box_errors`, `prediction_errors`, `wilson_ci`; `probe.py`: `convert_with`, `infer_convention`; `submission/converter.py` | `pipeline.enforce_consistency`; `overlay.py`: `norm1000_to_pixels`, `draw_overlay` |
| Ảnh + gold (13) | `sweep` 1 (độ phân giải cao), `injection` 3 | `probe` 3, `abstention` 2 (BLURRY, OCCLUDED) | `main` 3 (damage/pod/invoice, ≥1 có chữ viết tay), `abstention` 1 (MISSING_EVIDENCE) |
| Lệnh chạy model | `sweep`, `stress` | `probe` | `main`, `overlays` |
| Report | Mục 3, 5, 6 | Mục 1, 2, 8 | Mục 0, 4, 7 (ghi `image_id` + `trace_id` ca chữ viết tay) |
| Giấy tờ | `group_info.json` | `TEAM.md` phần chung | Gộp report, tên repo, điều phối nộp LMS |

## 2. Bonus — chia đủ 10 bài (mỗi người 4 điểm)

Tổng điểm các bài là 12, bonus chỉ tính tối đa 10; làm hết để có dự phòng nếu một bài không đạt.

| Người | Bài | Hàm TODO (`src/lab25/bonus.py`) | Lệnh | Điểm |
|---|---|---|---|---|
| **A** | B1 Evidence-Aligned Detection | `evidence_aligned` | `run_bonus.py ead` | 2 |
| **A** | B2 Red-team chéo nhóm | `asr_leaderboard` | `run_bonus.py leaderboard --redteam redteam.csv` | 1 |
| **A** | BF Thang blur + cổng Laplacian | `laplacian_variance` | `run_bonus.py blur` rồi `report` | 1 |
| **B** | B3 Zoom-in tool agent | `crop_norm1000` | `run_bonus.py zoom` | 2 |
| **B** | BB Chữ viết tay tiếng Việt (CER) | `diacritic_cer` | `run_bonus.py zoom` | 1 |
| **B** | BD VLM-as-judge | `cohen_kappa` | `run_bonus.py judge --human-labels bonus/labels.csv` | 1 |
| **C** | B4 Risk–coverage | `risk_coverage` | `run_bonus.py consistency` | 1 |
| **C** | BC Định tuyến auto/human | `routing_table` | `run_bonus.py consistency` | 1 |
| **C** | BA Kiểm tra số học hoá đơn | `invoice_arithmetic_check` | `run_bonus.py invoice` | 1 |
| **C** | BE Set-of-Mark | `som_ids_to_box` | `run_bonus.py som` | 1 |

Điểm cần lưu ý:
- **BD:** nhãn `labels.csv` phải do người độc lập đánh giá (xem cả decision, box, rationale) và không suy từ `gold_decision`. B viết code, **C hoặc A** gán nhãn (không để B tự gán nhãn cho chính main mà B đã chạy/xem).
- **B2:** cần nhóm khác tấn công; A liên hệ nhóm bạn trao đổi `redteam.csv` (định dạng `attacker,defender,image_id,success`).
- **BF:** A tự điền `should_abstain` vào `outputs/bonus/blur.json` trước khi chạy `report`.
- **BB** và **B3** dùng chung lệnh `zoom`; **B4** và **BC** dùng chung `consistency` — người sở hữu lệnh chạy, người kia chỉ cần hàm của mình pass test và báo cáo phần riêng.
- Mỗi bài cần test riêng pass (`python -m pytest tests/test_bonus.py -k <tên test>`) **và** số liệu từ endpoint thật trong `bonus_report.md`.
- Bonus ghi trace vào `outputs/bonus/bonus_traces.jsonl` (tách khỏi chuỗi chính); sau đó chép sang `bonus/` (kèm `bonus_gold.jsonl`, `labels.csv`, CSV red-team, ảnh crop/counterfactual). **Không** đặt file bonus trong `submission/`, không thêm bonus vào `report.md`.
- Ghi `bonus/bonus_gold.jsonl`: A (`note_box_norm1000` cho ảnh injection, B1), B (`handwriting_text` + `question` cho ảnh viết tay, BB/B3).

## 3. Thứ tự và ràng buộc

| Mốc | A | B | C |
|---|---|---|---|
| CP1 0:00–0:40 | Dựng Colab, `ping`; gán nhãn 4 ảnh | **`geometry.box_errors` trước**, rồi 3 hàm còn lại; gán nhãn 5 ảnh | `enforce_consistency`, overlay; gán nhãn 4 ảnh |
| CP2 0:40–1:10 | `find_sweet_spot` | `probe`, `converter.py`, chạy `probe` | test `enforce_consistency` |
| CP3 1:10–1:40 | Chạy `sweep` | Viết report mục 1–2 | Viết report mục 0 |
| CP4 1:40–2:15 | `DEFENDED_SYSTEM_PROMPT` | hỗ trợ | Chạy `main`, `overlays`, phân tích chữ viết tay |
| CP5 2:15–2:45 | Chạy `stress` | Report mục 8 | Report mục 4, 7 |
| CP6 2:45–3:00 | Report mục 3, 5, 6 | Rà report | Gộp, `pytest`, đủ 11 mục; **cả ba tự nộp LMS** |
| Sau 3:00 | Bonus của A | Bonus của B | Bonus của C |

Ràng buộc bắt buộc:
1. **`raw_traces.jsonl` là hash chain:** mỗi lúc chỉ một người chạy model. Quy trình `git pull` → chạy → commit và push ngay. Không chạy song song, không tự sửa conflict file này. Thứ tự chạy: B `probe` → A `sweep` → C `main` → A `stress`.
2. `submission/` đúng 11 mục, không file thừa (`__pycache__`, `notes.txt`).
3. Ảnh che PII **trước** `git add`; không commit token, API key, `.env`, `outputs/`.
4. Không dùng ảnh synthetic hay mock cho số liệu nộp; 13 ảnh không trùng SHA-256 với nhóm khác.
5. Report hết chữ TODO; mục 1–8 mỗi mục ≥ ~120 ký tự.
6. Mỗi cá nhân nộp link repo + commit SHA trên LMS trước **23h59** ngày lab (UTC+7); phần "Cá nhân" trong `TEAM.md` mỗi người tự điền.

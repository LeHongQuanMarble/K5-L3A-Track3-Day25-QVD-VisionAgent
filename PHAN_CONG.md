# PHÂN CÔNG NHÓM 3 NGƯỜI — Lab 25 Vision Agent

> File điều phối nội bộ, đặt ở gốc repo (không đặt trong `submission/` vì thư mục đó chỉ được có đúng 11 mục).
> Điền họ tên thật vào bảng dưới, khớp với `TEAM.md`, `submission/group_info.json` và mục 0 của `submission/report.md`.

| Người | Họ tên | MSSV | Vai trò khai báo |
|---|---|---|---|
| **A** | TODO | TODO | Infra & Sweep Lead + Stress Test |
| **B** | TODO | TODO | Data & Probe Lead |
| **C** | TODO | TODO | Core Pipeline Lead |

Nhóm 3 người: xoá dòng "Stress Test & QA Lead" ở `group_info.json`, `TEAM.md`, `report.md` mục 0.

## 0. Nguyên tắc chia: mỗi người sở hữu trọn một "lát dọc"

Mỗi lệnh model chỉ đọc ảnh của một số split nhất định, nên ảnh được chia theo **lệnh sẽ chạy trên chúng**. Người chạy lệnh nào thì sở hữu ảnh, code và mục report của lệnh đó. Nhờ vậy không ai phải chờ ảnh hay gold của người khác để chạy lệnh của mình.

| Lệnh | Đọc split | Chủ |
|---|---|---|
| `probe` | probe | **B** |
| `sweep` | sweep | **A** |
| `stress` | abstention + injection | **A** |
| `main`, `overlays` | main | **C** |

## 1. Phần bắt buộc

| | **A — Infra + Sweep + Stress** | **B — Probe + Converter** | **C — Main + Kiểm tra nhất quán** |
|---|---|---|---|
| Hạ tầng | Chạy Colab + ngrok, chia `VLM_BASE_URL`/`VLM_API_KEY`, `ping` | `prepare_images.py` + rà PII toàn bộ 13 ảnh trước khi push | `pytest`, rà `submission/` đúng 11 mục, xoá `__pycache__` |
| Code | `sweep.find_sweet_spot`; `prompts.DEFENDED_SYSTEM_PROMPT` | `geometry.iou`; `probe.convert_with`, `probe.infer_convention`; `submission/converter.py` | `geometry.box_errors`, `geometry.prediction_errors`, `geometry.wilson_ci`; `pipeline.enforce_consistency`; `overlay.py` (2 hàm) |
| Ảnh + gold | `sweep` 1, `abstention` 3 (BLURRY, OCCLUDED, MISSING_EVIDENCE), `injection` 3 (**7 ảnh**) | `probe` 3 (**3 ảnh**) | `main` 3: damage/pod/invoice, ≥1 chữ viết tay (**3 ảnh**) |
| Chạy model | `sweep`, `stress` | `probe` | `main`, `overlays` |
| Report | Mục 3, 5, 6 | Mục 1, 2, 8 | Mục 0, 4, 7 (ghi `image_id` + `trace_id` ca chữ viết tay) |
| Giấy tờ | `group_info.json` | `TEAM.md` phần chung | Gộp report, tên repo, điều phối nộp LMS |

Cân tải: A nhiều ảnh nhất nhưng ít code; B ít ảnh nhưng có converter + probe + bonus nặng; C nhiều hàm nhất. Ai chụp ảnh giúp ai cũng được, nhưng **người sở hữu slice là người che PII và gán nhãn**.

## 2. Bonus — chia đủ 10 bài (mỗi người 4 điểm)

Tổng các bài là 12 điểm, bonus chỉ tính tối đa 10; làm hết để có dự phòng.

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

Lưu ý:
- **BD:** nhãn `labels.csv` phải do người độc lập gán (xem cả decision, box, rationale), không suy từ `gold_decision`. B viết code; **A hoặc C** gán nhãn, B không tự gán.
- **B2:** cần nhóm khác trao đổi `redteam.csv` (`attacker,defender,image_id,success`); A liên hệ.
- **BF:** A điền `should_abstain` vào `outputs/bonus/blur.json` trước khi chạy `report`.
- `bonus_gold.jsonl`: A ghi `note_box_norm1000` cho ảnh injection (B1); B ghi `handwriting_text` + `question` cho ảnh chữ viết tay (BB/B3).
- Mỗi bài cần test riêng pass (`python -m pytest tests/test_bonus.py -k <tên test>`) **và** số liệu endpoint thật trong `bonus_report.md`.
- Kết quả ở `outputs/bonus/`, rồi chép sang `bonus/`. **Không** đặt file bonus trong `submission/`, không thêm bonus vào `report.md`.

## 3. Phụ thuộc giữa các người

### 3.1 Bài chính

| Cần | Ai cần | Ai cung cấp | Cách gỡ nghẽn |
|---|---|---|---|
| `geometry.box_errors` | A, B, C (công cụ `annotate_boxes.py` import hàm này nên **không lưu được gold có box nếu chưa làm**) | C | C làm **đầu tiên** (~10 phút), push ngay. Trong lúc chờ, ai cũng chụp ảnh + che PII được |
| `geometry.iou`, `wilson_ci`, `prediction_errors` | `metrics.py` (lệnh `report`) | B (`iou`), C (hai hàm còn lại) | Không chặn lệnh model nào; chỉ chặn `report` ở cuối |
| Endpoint Colab | B (`probe`), A (`sweep`, `stress`), C (`main`) | A | A dựng + `ping` trước mọi việc khác, báo URL/key vào nhóm chat |
| `converter.py` đã điền đúng | A (`sweep`, `stress`), C (`main`) | B | `probe` chạy sớm nhất. Giả thuyết ban đầu của B: `norm1000` + `xyxy` (theo READING.md); **vẫn phải khẳng định bằng số đo** của `probe` rồi mới ghi vào converter |
| `raw_traces.jsonl` (hash chain, một người ghi mỗi lần) | Tất cả | — | Chạy lần lượt: B `probe` → A `sweep` → C `main` → A `stress`; mỗi lượt `git pull` → chạy → commit + push ngay |
| `DEFENDED_SYSTEM_PROMPT` | A (`stress`) | A | Cùng một người, không chờ ai |
| Gold của abstention/injection | A (`stress`) | A | Cùng một người nhờ chia theo lát dọc |
| Gold của main | C (`main`) | C | Cùng một người |
| Mọi lệnh model + `report` | Mục 3–7 của report | người chạy lệnh | Mỗi người viết mục của mình ngay sau khi chạy xong |

**Chuỗi phụ thuộc thực sự chỉ còn 3 điểm:** (1) `box_errors` của C → gán gold; (2) endpoint của A → mọi lệnh model; (3) `converter` của B → `sweep`, `main`, `stress`. Phần còn lại độc lập.

### 3.2 Bonus

Mọi hàm bonus thuần (`cohen_kappa`, `diacritic_cer`, `som_ids_to_box`, `laplacian_variance`, `crop_norm1000`, `asr_leaderboard`, `risk_coverage`, `routing_table`, `invoice_arithmetic_check`, `evidence_aligned`) viết và test được ngay bằng mock, **không chờ ai**. Chỉ phần **chạy lệnh bonus thật** mới có phụ thuộc (đối chiếu `src/run_bonus.py`):

| Lệnh bonus | Đọc split | Cần chờ |
|---|---|---|
| `ead` (B1) | injection | gold injection của A + `converter` của B |
| `zoom` (B3, BB) | ảnh trong `bonus_gold.jsonl` (chữ viết tay, thuộc main) | gold main của C + `bonus_gold.jsonl` |
| `consistency` (B4, BC) | main + abstention | gold main của C và abstention của A |
| `invoice` (BA), `som` (BE), `blur` (BF) | main | gold main của C (+ `converter` với `som`, `blur`) |
| `judge` (BD) | `predictions_main.jsonl` | C đã chạy `main`, và người độc lập đã gán `labels.csv` |
| `leaderboard` (B2) | `redteam.csv` | nhóm khác |

Ghi chú: tôi chưa kiểm tra `bonus_traces.jsonl` có hash chain như `raw_traces.jsonl` hay không, nên bonus cũng chạy **lần lượt, mỗi lúc một người**.

## 4. Thứ tự làm việc

| Mốc | A | B | C |
|---|---|---|---|
| CP1 0:00–0:40 | Dựng Colab, `ping`; chụp + che PII 7 ảnh | Chụp + che PII 3 ảnh probe; viết `iou`, `convert_with`, `infer_convention` (test bằng mock) | **`box_errors` trước (push ngay)**, rồi `prediction_errors`, `wilson_ci`; chụp + che PII 3 ảnh main |
| CP2 0:40–1:10 | Gán gold 7 ảnh; `find_sweet_spot` | Gán gold probe; **chạy `probe`**; điền `converter.py` + push | `enforce_consistency`, `overlay`; gán gold main |
| CP3 1:10–1:40 | **Chạy `sweep`** | Report mục 1, 2 | Test `pytest`; báo cả nhóm khi gold main xong |
| CP4 1:40–2:15 | `DEFENDED_SYSTEM_PROMPT` | Rà PII toàn bộ ảnh; bắt đầu bonus (hàm thuần) | **Chạy `main`, `overlays`**; phân tích chữ viết tay |
| CP5 2:15–2:45 | **Chạy `stress`**; report mục 3, 5, 6 | Report mục 8 | Report mục 0, 4, 7 |
| CP6 2:45–3:00 | Rà report | Rà report | Gộp, `pytest`, đủ 11 mục; **cả ba tự nộp LMS** |
| Sau 3:00 | Bonus của A | Bonus của B | Bonus của C |

## 5. Ràng buộc bắt buộc

1. **`raw_traces.jsonl` là hash chain:** không chạy song song, không tự sửa conflict file này.
2. `submission/` đúng 11 mục, không file thừa (`__pycache__`, `notes.txt`).
3. Che PII **trước** `git add`; không commit token, API key, `.env`, `outputs/`.
4. Không dùng ảnh synthetic hay mock cho số liệu nộp; 13 ảnh không trùng SHA-256 với nhóm khác.
5. Sửa ảnh sau khi gán nhãn thì SHA đổi, phải gán nhãn lại ảnh đó.
6. Report hết chữ TODO; mục 1–8 mỗi mục ≥ ~120 ký tự.
7. Mỗi cá nhân nộp link repo + commit SHA trên LMS trước **23h59** ngày lab (UTC+7); phần "Cá nhân" trong `TEAM.md` mỗi người tự điền.
8. Ba người cùng sửa `geometry.py` (mỗi người một hàm khác nhau): `git pull --rebase` trước khi push để tránh conflict.

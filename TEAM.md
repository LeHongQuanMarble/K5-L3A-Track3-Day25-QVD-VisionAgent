# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** QVD
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** https://github.com/LeHongQuanMarble/K5-L3A-Track3-Day25-QVD-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Lê Hồng Quân | 2A202603705 | Infra & Sweep Lead + Stress Test | Colab/ngrok, sweep, stress, mục 3/5/6 |
| 2 | Nguyễn Hoàng Việt | 2A202603487 | Data & Probe Lead | `geometry.iou`, `probe.convert_with`, `probe.infer_convention`, ảnh + gold probe, report mục 1, 2, 8 |
| 3 | Hồ Anh Dũng | 2A202603XXX | Core Pipeline Lead | `geometry` (box_errors, prediction_errors, wilson_ci), `enforce_consistency`, `overlay.py`, ảnh + gold main, report mục 4, 7 |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## LeHongQuan-2A202603705

- Vai trò: Infra & Sweep Lead + Stress Test (nhóm 3 người).
- Phần đã làm (file / commit): dựng Colab + ngrok và `ping`; `sweep.find_sweet_spot`; `prompts.DEFENDED_SYSTEM_PROMPT`; bonus B1/B2/BF trong `bonus.py` (commit `5b512c7`); ảnh + gold cho sweep, abstention, injection và chạy `sweep`, `stress` (commit `1fcf39a`); điền `converter.py`; chạy `probe`, `main`, `overlays` và các bonus B1, B3/BB, B4/BC, BA, BE, BF (commit `f91546e`); report mục 3, 5, 6. Phần `convert_with`, `infer_convention`, `crop_norm1000`, `diacritic_cer`, `cohen_kappa` được viết cùng công cụ AI (Claude Code).
- Điều đã hiểu được: model Qwen3-VL trả box ở hệ norm1000 xyxy, nên phải đo bằng probe thay vì đoán; hệ số "sống" của box không giảm khi giảm max_pixels xuống 100352 trên một ảnh, nghĩa là cần thử mức thấp hơn mới tìm được điểm gãy; baseline bị giấy note lừa 2/3 ca, và Zero-Trust prompt đưa ASR về 0/3 nhưng chưa đo false abstain trên ảnh sạch; decision đúng chưa chắc bằng chứng đúng (`pod_01`: đúng APPROVE nhưng khoanh sai vùng).
- Khó khăn và cách xử lý: Colab/ngrok bị ngắt giữa chừng, phải chạy lại notebook và lấy API key mới; Openverse bị Cloudflare chặn nên chuyển sang Wikimedia Commons; ảnh abstention/injection phải tự chỉnh từ ảnh thật vì không có sẵn, và đã ghi rõ điều đó trong report. Gold do AI gán, chưa được người khác kiểm tra.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

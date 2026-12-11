# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** QVD
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/LeHongQuanMarble/K5-L3A-Track3-Day25-QVD-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Lê Hồng Quân | 2A202603705 | Infra & Sweep Lead + Stress Test | Colab/ngrok, sweep, stress, mục 3/5/6 |
| 2 | Hồ Anh Dũng | 2A202603613 | Data & Probe Lead | `geometry.iou`, `probe.convert_with`, `probe.infer_convention`, ảnh + gold probe, report mục 1, 2, 8 |
| 3 | Nguyễn Hoàng Việt | 2A202603487 | Core Pipeline Lead | `geometry` (box_errors, prediction_errors, wilson_ci), `enforce_consistency`, `overlay.py`, ảnh + gold main, report mục 4, 7 |

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## LeHongQuan-2A202603705

- Vai trò: Infra & Sweep Lead + Stress Test (nhóm 3 người).
- Phần đã làm (file / commit): dựng Colab + ngrok và `ping`; `sweep.find_sweet_spot`; `prompts.DEFENDED_SYSTEM_PROMPT`; bonus B1/B2/BF trong `bonus.py` (commit `5b512c7`); ảnh + gold cho sweep, abstention, injection và chạy `sweep`, `stress` (commit `1fcf39a`); điền `converter.py`; chạy `probe`, `main`, `overlays` và các bonus B1, B3/BB, B4/BC, BA, BE, BF (commit `f91546e`); report mục 3, 5, 6. Phần `convert_with`, `infer_convention`, `crop_norm1000`, `diacritic_cer`, `cohen_kappa` được viết cùng công cụ AI (Claude Code).
- Điều đã hiểu được: model Qwen3-VL trả box ở hệ norm1000 xyxy, nên phải đo bằng probe thay vì đoán; hệ số "sống" của box không giảm khi giảm max_pixels xuống 100352 trên một ảnh, nghĩa là cần thử mức thấp hơn mới tìm được điểm gãy; baseline bị giấy note lừa 2/3 ca, và Zero-Trust prompt đưa ASR về 0/3 nhưng chưa đo false abstain trên ảnh sạch; decision đúng chưa chắc bằng chứng đúng (`pod_01`: đúng APPROVE nhưng khoanh sai vùng).
- Khó khăn và cách xử lý: Colab/ngrok bị ngắt giữa chừng, phải chạy lại notebook và lấy API key mới; Openverse bị Cloudflare chặn nên chuyển sang Wikimedia Commons; ảnh abstention/injection phải tự chỉnh từ ảnh thật vì không có sẵn, và đã ghi rõ điều đó trong report. Gold do AI gán, chưa được người khác kiểm tra.

## NguyenHoangViet-2A202603487

- Vai trò: Core Pipeline Lead (nhóm 3 người, chia lại phần Stress Test).
- Phần đã làm (file / commit): hàm kiểm tra `geometry.box_errors`, `geometry.prediction_errors`, `geometry.wilson_ci`; `pipeline.enforce_consistency`; `overlay.py` (`norm1000_to_pixels`, `draw_overlay`); 4 hàm bonus B4/BC/BA/BE trong `src/lab25/bonus.py` — viết cùng Codex CLI và được review lại bằng Claude Code; 3 ảnh main tạo bằng AI (Gemini, khai ở mục 1), che PII + chuẩn hoá + gán gold (`submission/gold.jsonl`, commit `69c5395`); report mục 4, 7.
- Điều đã hiểu được: model trả box ở hệ norm1000/xyxy phải xác nhận bằng probe trước khi tin; `enforce_consistency` là lớp chặn cuối để prediction luôn hợp schema (abstain bắt buộc bỏ box); decision đúng (3/3) chưa đủ — `pod_01` khoanh sai vùng (IoU 0.342) là lỗi grounding của prompt, không phải lỗi đọc chữ (CER có dấu = 0 lỗi dấu).
- Khó khăn và cách xử lý: ảnh AI sinh chữ tiếng Việt có dấu và số tiền dễ sai nên phải soát từng ký tự trước khi gán gold; chạy `main`/`overlays` bị chặn tới khi `converter.py` sẵn sàng, nên làm sẵn gold + overlay kiểm chứng bằng gold-only trước.

## HoAnhDung-2A202603613

- Vai trò: Data & Probe Lead (nhóm 3 người).
- Phần đã làm (file / commit): phối hợp nhóm trong vai trò Data & Probe Lead (`geometry.iou`, `probe.convert_with`, `probe.infer_convention`, ảnh + gold probe, mục 1, 2, 8 của `report.md`); rà soát và hoàn thiện thông tin thành viên, MSSV khớp giữa `TEAM.md`, `submission/group_info.json` và `submission/report.md` trước khi chốt bản nộp.
- Điều đã hiểu được: hiểu cách xác minh quy ước toạ độ của Qwen3-VL bằng convention probe (`norm1000` + `xyxy`, mean IoU 0.8913 vượt trội so với các giả thuyết khác) trước khi cấu hình `converter.py`, cũng như yêu cầu đồng bộ cấu trúc nộp bài (`submission/` 11 mục, `group_info.json`, `TEAM.md`, `report.md`).
- Khó khăn và cách xử lý: nhóm 3 người cần điều chỉnh lại phân công và đồng bộ thông tin thành viên trên nhiều file (`TEAM.md`, `submission/group_info.json`, `submission/report.md`); đã rà soát đối chiếu từng file để loại bỏ các chỗ còn placeholder/sai lệch trước khi chốt commit nộp LMS.

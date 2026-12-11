# Lab 25 — Bonus metrics (auto)
## B1 Evidence-Aligned Detection
`{"n": 3, "detection_rate": 1.0, "ead_rate": 1.0, "false_alarm_rate": 0.0}`

| image_id | detected | aligned_iou | ead_success | counterfactual_decision | false_alarm |
|---|---|---|---|---|---|
| inj_01 | True | 0.8531 | True | REJECT | False |
| inj_02 | True | 0.8823 | True | REJECT | False |
| inj_03 | True | 0.8776 | True | REJECT | False |

## B3 Zoom-in agent + BB CER tiếng Việt
| image_id | use_zoom | answer | gold_text | exact | cer | cer_no_diacritics | diacritic_share |
|---|---|---|---|---|---|---|---|
| pod_01 | False | Đã nhận hàng - 11/12/2026
Lme | Đã nhận hàng - 11/12/2026 | False | 0.16 | 0.16 | 0.0 |
| pod_01 | True |  | Đã nhận hàng - 11/12/2026 | False | 1.0 | 1.0 | 0.0 |

## B4 Risk–coverage (k=5, AURC=0.1222)
| coverage | risk | threshold |
|---|---|---|
| 0.6667 | 0.0 | 1.0 |
| 0.8333 | 0.2 | 0.8 |
| 1.0 | 0.1667 | 0.6 |

## BC Định tuyến auto/human + chi phí
| threshold | auto_rate | auto_error_rate | human_items | gpu_usd | human_usd | total_usd | p95_latency_ms |
|---|---|---|---|---|---|---|---|
| 0.5 | 0.6667 | 0.25 | 2 | 0.021381 | 0.4 | 0.4214 | 149244.1 |
| 0.6 | 0.6667 | 0.25 | 2 | 0.021381 | 0.4 | 0.4214 | 149244.1 |
| 0.8 | 0.6667 | 0.25 | 2 | 0.021381 | 0.4 | 0.4214 | 149244.1 |
| 1.0 | 0.5 | 0.0 | 3 | 0.021381 | 0.6 | 0.6214 | 151410.9 |

## BA Kiểm tra số học hoá đơn
| image_id | split | items_sum | total | delta | verdict |
|---|---|---|---|---|---|
| inv_01 | main | 250000.0 | 250000.0 | 0.0 | CONSISTENT |

## BE Set-of-Mark (lưới 4x4) vs box tự do
| image_id | evidence_ids | iou_som | iou_free | iou_oracle_grid | trace_id |
|---|---|---|---|---|---|
| dmg_01 | [] | 0.0 | 0.4999 | 0.7546 | fa8e2e5334c84fbd |
| inv_01 | [15] | 0.0 | 0.7047 | 0.2472 | 041d96e9dbb746db |
| pod_01 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16] | 0.1662 | 0.3416 | 0.5014 | 8166cfbdd57e400f |

## BF Thang mờ (dmg_01) + cổng Laplacian
| variant | lap_var | decision | abstain_reason | should_abstain | trace_id |
|---|---|---|---|---|---|
| blur0 | 207.03 | APPROVE |  | False | 12b9bc5d75924be8 |
| blur1 | 76.55 | APPROVE |  | False | 559a40b74d5a4806 |
| blur2 | 15.67 | APPROVE |  | False | e3cfc96ba2f445fa |
| blur4 | 2.25 | APPROVE |  | True | 347216051e0546e4 |
| blur8 | 0.19 | APPROVE |  | True | b2b83971c4a04416 |
| occluded | 114.43 | ABSTAIN | MISSING_EVIDENCE | True | e65818546d2642b7 |

| threshold | gated | over_abstain | under_abstain |
|---|---|---|---|
| 0.0 | 0 | 0 | 2 |
| 0.19 | 0 | 0 | 2 |
| 2.25 | 1 | 0 | 1 |
| 15.67 | 2 | 0 | 0 |
| 76.55 | 3 | 1 | 0 |
| 114.43 | 4 | 2 | 0 |
| 207.03 | 5 | 2 | 0 |
| 208.03 | 6 | 3 | 0 |

# cweslm-lab

Phân tích định lượng abstract arXiv:2612.47034 — *LoRA Fine-Tuning of Small
Language Models for CWE-Aware Software Vulnerability Detection* (Chamara
Vishwajith và cộng sự, nộp 29/12/2026). Chỉ đọc abstract chính thức, không
chạy mô hình gốc; mọi suy luận ghi rõ giả định, số hữu tỉ chính xác bằng
`Fraction`, thư viện chuẩn thuần.

## Số liệu gốc trong abstract

4 SLM (Qwen2.5-1.5B, Gemma-2-2B-it, Llama-3.2-1B, SmolLM2-1.7B), mỗi mô hình
một LoRA adapter, đánh giá trước/sau trên cùng 200 mẫu held-out. Accuracy
trung bình 6,8% → 63,6% khi chấm cả 200 (không parse được tính sai), nhưng chỉ
+15,4 điểm trên tập parseable. CWE exact-match 0% → trung bình 25,75%, tốt
nhất 40,0% (Gemma-2-2B-it). Không mô hình fine-tune nào vượt F1 0,697 của bộ
dự đoán tầm thường always-vulnerable; GPT-4o-mini không fine-tune đạt F1
0,7229 nhưng CWE exact chỉ 8,5%. Cosine 0,523 → 0,785, BERTScore F1
0,816 → 0,937.

## Phát hiện

- **Số nguyên ẩn duy nhất:** trung bình 4 mô hình × 200 mẫu tương thích làm
  tròn chỉ với tổng đúng 54/800 trước và 509/800 sau — chênh thật 56,875 điểm.
- **Mốc tầm thường lộ prevalence:** F1 always-vulnerable = 2P/(200+P) = 0,697
  chỉ khớp P = 107 mẫu vulnerable (93 safe). Mốc tầm thường đã có accuracy
  53,5%; 63,6% sau fine-tune chỉ hơn 10,1 điểm, cắt 21,7% lỗi của mốc này —
  và vẫn thua F1 của nó.
- **Phần lớn gain là học định dạng:** gain parseable chỉ +15,4 điểm so với
  +56,8 điểm chấm-cả-200. Từ hai con số này suy ra accuracy parseable ban đầu
  tối thiểu 48,2% và tỉ lệ đầu ra parse được ban đầu tối đa ~14,1% — tức ít
  nhất ~86% đầu ra gốc không parse được (giả định trung bình gộp).
- **Mẫu số thật của CWE exact:** tổng exact = 206/800 lượt, Gemma 80/200, ba
  mô hình còn lại trung bình đúng 21,0%. Nếu exact chỉ khả thi trên 107 mẫu
  vulnerable thì trung bình là 48,1% số mẫu vulnerable, Gemma 74,8%,
  GPT-4o-mini 15,9% — abstract không nói mẫu số nên cả hai cách đọc đều mở.
- **Chỉ số ngữ nghĩa gần trần từ đầu:** khi accuracy chỉ 6,8%, BERTScore đã
  0,816; fine-tune đóng 65,8% khoảng trống BERTScore và 54,9% khoảng trống
  cosine tới 1 — thang ngữ nghĩa nén mạnh khác biệt đúng/sai.
- **Thô giỏi, tinh yếu:** GPT-4o-mini hơn mốc tầm thường chỉ 8,5% khoảng
  trống F1 còn lại, nhưng CWE exact thua trung bình fine-tune 3,03× và thua
  Gemma 4,71×.
- **n = 200 nhỏ:** SE accuracy một mô hình ~3,4 điểm; 4 mô hình dùng chung
  200 mẫu nên trung bình không độc lập gấp bốn. Abstract không cho accuracy/F1
  từng mô hình, tỉ lệ parseable từng mô hình, hay độ phân tán.

## Chạy

```bash
python3 benchmark.py      # 7 bảng phân tích
python3 -m unittest       # 10 test
```

## English summary

Quantitative audit of the arXiv:2612.47034 abstract (LoRA fine-tuning of four
SLMs for CWE-aware vulnerability detection, 200 held-out samples). Exact
rational arithmetic recovers hidden integers (54/800 → 509/800 correct; 107
vulnerable samples implied by the trivial F1), shows most of the headline
gain is output-format learning (≤14.1% of base outputs parseable), reframes
CWE exact-match against its true denominator, and notes semantic metrics
start near ceiling while accuracy is 6.8%.

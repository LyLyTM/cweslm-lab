from fractions import Fraction as F
from cweslm_lab import *

def pct(x): return f"{float(x)*100:.2f}%"

print("== 1. Số nguyên ẩn sau trung bình 4 mô hình x 200 mẫu ==")
print("tổng đúng trước tương thích 6,8%:", total_correct_bounds(ACC_PRE), "/800")
print("tổng đúng sau tương thích 63,6%:", total_correct_bounds(ACC_POST), "/800")
print("chênh lệch thật (điểm):", float(F(509-54, 800)*100))

print("\n== 2. Mốc tầm thường always-vulnerable ==")
p = positives_from_trivial_f1()
print("số mẫu vulnerable suy ra từ F1=0,697:", p, "-> accuracy/precision tầm thường", pct(F(p[0], N)))
print("accuracy sau FT 63,6% hơn mốc:", 63.6 - p[0]/2, "điểm; cắt lỗi",
      pct((F(200-p[0], 200) - F(364, 1000)) / F(200-p[0], 200)))

print("\n== 3. Phần lớn gain là học định dạng ==")
b = parseable_bounds()
print("accuracy parseable ban đầu tối thiểu:", pct(b["a0_min"]),
      "| tỉ lệ parse được ban đầu tối đa:", pct(b["r0_max"]))
print("gain chấm-cả-200: 56,8 điểm vs gain parseable: 15,4 điểm")

print("\n== 4. CWE exact-match: mẫu số thật ==")
c = cwe_counts()
print(c)
print("nếu exact chỉ tính trên mẫu vulnerable (107/mô hình): trung bình",
      pct(F(206, 428)), "| Gemma", pct(F(80, 107)), "| GPT-4o-mini", pct(F(17, 107)))
print("3 mô hình còn lại trung bình:", float(c["rest_avg_pct"]), "% (trên 200)")

print("\n== 5. Chỉ số ngữ nghĩa gần trần từ đầu ==")
print("cosine 0,523->0,785 đóng", pct(gap_closed(COS_PRE, COS_POST)), "khoảng trống tới 1")
print("BERTScore 0,816->0,937 đóng", pct(gap_closed(BERT_PRE, BERT_POST)), "khoảng trống tới 1")
print("khi accuracy chỉ 6,8%, BERTScore đã 0,816")

print("\n== 6. GPT-4o-mini: thô giỏi, tinh yếu ==")
print("F1 0,7229 vs tầm thường 0,697: cắt", pct(gap_closed(TRIVIAL_F1, GPT_F1)), "khoảng trống F1")
print("CWE exact 8,5% vs trung bình FT 25,75% (x", float(CWE_AVG/GPT_CWE),
      ") vs Gemma 40,0% (x", float(CWE_BEST/GPT_CWE), ")")

print("\n== 7. Độ không chắc chắn n=200 ==")
print("SE accuracy ~63,6% một mô hình:", round(se_accuracy()*100, 2), "điểm")
print("4 mô hình dùng chung 200 mẫu nên trung bình không độc lập x4")

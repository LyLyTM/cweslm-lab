"""Phân tích định lượng abstract arXiv:2612.47034 (LoRA SLM phát hiện lỗ hổng CWE).

Chỉ dùng số liệu in trong abstract; mọi suy luận đều ghi rõ giả định.
Thư viện chuẩn thuần, số hữu tỉ chính xác bằng Fraction.
"""
from fractions import Fraction as F
import math

N = 200          # mẫu held-out mỗi mô hình
MODELS = 4
ACC_PRE = F(68, 1000)    # 6,8% trung bình 4 mô hình, chấm cả 200
ACC_POST = F(636, 1000)  # 63,6%
PARSEABLE_GAIN_PP = F(154, 10)  # +15,4 điểm trên tập parseable
CWE_AVG = F(2575, 10000)  # 25,75%
CWE_BEST = F(40, 100)     # Gemma-2-2B-it
GPT_CWE = F(85, 1000)     # 8,5%
TRIVIAL_F1 = F(697, 1000)
GPT_F1 = F(7229, 10000)
COS_PRE, COS_POST = F(523, 1000), F(785, 1000)
BERT_PRE, BERT_POST = F(816, 1000), F(937, 1000)


def total_correct_bounds(pct_printed: F) -> list[int]:
    """Tổng số đúng trên 4x200=800 lượt tương thích làm tròn 1 chữ số thập phân."""
    return [t for t in range(MODELS * N + 1)
            if abs(F(t, MODELS * N) * 100 - pct_printed * 100) <= F(5, 100)]


def positives_from_trivial_f1() -> list[int]:
    """Always-vulnerable: F1 = 2P/(N+P). Tìm P nguyên cho F1 làm tròn 0,697."""
    return [p for p in range(N + 1)
            if abs(F(2 * p, N + p) - TRIVIAL_F1) < F(5, 10000)]


def parseable_bounds() -> dict:
    """r0*a0=6,8%, r1*a1=63,6%, a1-a0=15,4 điểm, r<=1.

    a1 >= 63,6% (vì r1<=1) nên a0 >= 48,2% và tỉ lệ parse được ban đầu
    r0 = 6,8/a0 <= 14,1%: ít nhất ~86% đầu ra ban đầu không parse được
    (giả định trung bình cộng của 4 mô hình xấp xỉ một mô hình gộp).
    """
    a1_min = ACC_POST
    a0_min = a1_min - PARSEABLE_GAIN_PP / 100
    return {"a0_min": a0_min, "r0_max": ACC_PRE / a0_min}


def cwe_counts() -> dict:
    total = CWE_AVG * MODELS * N          # 206
    best = CWE_BEST * N                   # 80
    rest = total - best                   # 126 trên 3 mô hình còn lại
    return {"total": total, "best": best, "rest_avg_pct": rest / (3 * N) * 100,
            "gpt": GPT_CWE * N}


def gap_closed(pre: F, post: F, ceiling: F = F(1)) -> F:
    return (post - pre) / (ceiling - pre)


def se_accuracy(p: float = 0.636, n: int = N) -> float:
    return math.sqrt(p * (1 - p) / n)

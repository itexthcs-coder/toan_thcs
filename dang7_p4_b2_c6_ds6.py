# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang7_p4_b2_c6_ds6(self):
    # Dạng 7: Tìm các phân số lớn hơn 1 trong danh sách gồm phân số âm, < 1, số nguyên, > 1 rồi đổi hỗn số
    while True:
        b1, b2 = random.sample([4, 5, 6, 8, 9], 2)
        q1 = random.randint(2, 5)
        q2 = random.randint(2, 5)
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(q1 * b1 + r1, b1)
        f2 = Fraction(q2 * b2 + r2, b2)
        if f1 != f2:
            break

    k1 = random.randint(2, 3)
    raw1 = (f1.numerator * k1, b1 * k1)  # > 1 chua toi gian
    raw2 = (f2.numerator, b2)            # > 1 toi gian
    f_neg = (-random.choice([3, 5, 7]), random.choice([4, 8]))
    f_lt1 = (random.choice([3, 5]), random.choice([7, 8, 9]))
    k_int = random.randint(2, 5)
    b_int = random.choice([3, 4, 6])
    f_int = (k_int * b_int, b_int)       # bang so nguyen (> 1 nhung chia het nen khong viet duoc thanh hon so co phan phan so)

    cands = [raw1, raw2, f_neg, f_lt1, f_int]
    random.shuffle(cands)
    cands_str = '; '.join(['\\dfrac{%s}{%s}' % (a, b) for a, b in cands])

    # Tim so lon hon 1 thu su
    gt1 = sorted([(f1, raw1, (q1, r1, b1)), (f2, raw2, (q2, r2, b2))], key=lambda x: x[0])

    noidungcauhoi = ('''Cho các phân số: $%s$.
\\begin{enumEX}[a)]{1}
\\item Tìm các phân số lớn hơn $1$ mà không phải là số nguyên trong các phân số đã cho và giải thích vì sao các phân số còn lại không viết được dưới dạng hỗn số dương.
\\item Rút gọn (nếu cần) rồi viết các phân số tìm được ở câu a) dưới dạng hỗn số dương và so sánh chúng.
\\end{enumEX}''' % (cands_str))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item So sánh từng phân số với $1$:\\\\
- $\\dfrac{%s}{%s} < 0 < 1$ (phân số âm) nên không viết được thành hỗn số dương.\\\\
- $\\dfrac{%s}{%s}$ có $0 < %s < %s$ nên nhỏ hơn $1$, không viết được thành hỗn số dương.\\\\
- $\\dfrac{%s}{%s} = %s$ là một số nguyên dương (chia hết, số dư bằng $0$) nên không viết được thành hỗn số có phần phân số khác $0$.\\\\
- Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ đều lớn hơn $1$ và tử số không chia hết cho mẫu số nên viết được thành hỗn số dương.
\\item Đổi các phân số tìm được sang hỗn số dương:\\\\
- $\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ (rút gọn cho $%s$, rồi chia $%s$ cho $%s$ được thương $%s$ dư $%s$).\\\\
- $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ (chia $%s$ cho $%s$ được thương $%s$ dư $%s$).\\\\
So sánh: $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$ (tức là $%s\\dfrac{%s}{%s} < %s\\dfrac{%s}{%s}$).
\\end{enumEX}''' % (
        f_neg[0], f_neg[1],
        f_lt1[0], f_lt1[1], f_lt1[0], f_lt1[1],
        f_int[0], f_int[1], k_int,
        raw1[0], raw1[1], raw2[0], raw2[1],
        raw1[0], raw1[1], f1.numerator, f1.denominator, q1, r1, b1, k1, f1.numerator, b1, q1, r1,
        raw2[0], raw2[1], q2, r2, b2, f2.numerator, b2, q2, r2,
        gt1[0][1][0], gt1[0][1][1], gt1[1][1][0], gt1[1][1][1],
        gt1[0][2][0], gt1[0][2][1], gt1[0][2][2],
        gt1[1][2][0], gt1[1][2][1], gt1[1][2][2]
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

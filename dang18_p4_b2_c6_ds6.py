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

def bt_dang18_p4_b2_c6_ds6(self):
    # Dạng 18: Bài toán thực tế chia đều bánh/táo cho hai nhóm thành hỗn số dương và so sánh
    while True:
        k1 = random.choice([4, 5, 6])
        k2 = random.choice([x for x in [4, 5, 6, 8] if x != k1])
        q = random.randint(2, 4)
        r1 = random.choice([i for i in range(1, k1) if math.gcd(i, k1) == 1])
        r2 = random.choice([i for i in range(1, k2) if math.gcd(i, k2) == 1])
        N1 = q * k1 + r1
        N2 = q * k2 + r2
        f1 = Fraction(N1, k1)
        f2 = Fraction(N2, k2)
        if f1 != f2:
            break

    mc = math.lcm(k1, k2)
    m1, m2 = N1 * (mc // k1), N2 * (mc // k2)
    sym = '>' if f1 > f2 else '<'
    more_grp = 'nhóm 1' if f1 > f2 else 'nhóm 2'
    add1 = k1 - r1
    add2 = k2 - r2

    noidungcauhoi = ('''Cô giáo chia đều $%s$ chiếc bánh giống nhau cho $%s$ học sinh ở nhóm 1 và chia đều $%s$ chiếc bánh cùng loại cho $%s$ học sinh ở nhóm 2.
\\begin{enumEX}[a)]{1}
\\item Hỏi mỗi học sinh ở nhóm 1 và nhóm 2 nhận được mấy chiếc bánh (viết kết quả dưới dạng phân số và hỗn số dương)?
\\item Học sinh ở nhóm nào nhận được phần bánh nhiều hơn? Mỗi nhóm cần bổ sung thêm ít nhất bao nhiêu chiếc bánh nữa để mỗi bạn đều nhận đủ phần nguyên tiếp theo là $%s$ chiếc bánh?
\\end{enumEX}''' % (N1, k1, N2, k2, q + 1))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item - Mỗi học sinh ở nhóm 1 nhận được $%s : %s = \\dfrac{%s}{%s}$ chiếc bánh.\\\\
Vì $%s = %s \\cdot %s + %s$ nên viết dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$ chiếc bánh.\\\\
- Mỗi học sinh ở nhóm 2 nhận được $%s : %s = \\dfrac{%s}{%s}$ chiếc bánh.\\\\
Vì $%s = %s \\cdot %s + %s$ nên viết dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$ chiếc bánh.
\\item Quy đồng hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ về mẫu chung $\\text{BCNN}(%s, %s) = %s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$, tức là học sinh ở %s nhận được phần bánh nhiều hơn.\\\\
Để mỗi học sinh nhận đủ $%s$ chiếc bánh nguyên:\\\\
- Nhóm 1 cần tổng cộng $%s \\cdot %s = %s$ chiếc, nên cần thêm $%s - %s = %s$ chiếc bánh.\\\\
- Nhóm 2 cần tổng cộng $%s \\cdot %s = %s$ chiếc, nên cần thêm $%s - %s = %s$ chiếc bánh.
\\end{enumEX}''' % (
        N1, k1, N1, k1, N1, q, k1, r1, q, r1, k1,
        N2, k2, N2, k2, N2, q, k2, r2, q, r2, k2,
        N1, k1, N2, k2, k1, k2, mc,
        N1, k1, m1, mc, N2, k2, m2, mc,
        m1, sym, m2, N1, k1, sym, N2, k2, more_grp,
        q + 1,
        k1, q + 1, k1 * (q + 1), k1 * (q + 1), N1, add1,
        k2, q + 1, k2 * (q + 1), k2 * (q + 1), N2, add2
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

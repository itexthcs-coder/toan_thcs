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

def bt_dang12_p4_b2_c6_ds6(self):
    # Dạng 12: Tìm tất cả các số tự nhiên n để A/n viết thành hỗn số dương có phần nguyên bằng q
    while True:
        q = random.randint(2, 6)
        n_low = random.randint(4, 16)
        n_high = n_low + random.randint(1, 3)
        lo = q * n_high + 1
        hi = (q + 1) * n_low - 1
        if lo <= hi:
            A = random.randint(lo, hi)
            valid_n = [n for n in range(1, A + 1) if q * n < A < (q + 1) * n]
            if 2 <= len(valid_n) <= 5:
                break

    ns_str = '; '.join([str(n) for n in valid_n])
    rows = []
    for n in valid_n:
        fr = Fraction(A, n)
        qn = fr.numerator // fr.denominator
        rn = fr.numerator % fr.denominator
        if n == fr.denominator:
            rows.append('$n = %s \\Rightarrow \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$' % (n, A, n, qn, rn, fr.denominator))
        else:
            rows.append('$n = %s \\Rightarrow \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$' % (n, A, n, fr.numerator, fr.denominator, qn, rn, fr.denominator))

    n_min = valid_n[0]
    fr_max = Fraction(A, n_min)
    q_m = fr_max.numerator // fr_max.denominator
    r_m = fr_max.numerator % fr_max.denominator

    noidungcauhoi = ('''Cho phân số $P = \\dfrac{%s}{n}$ với $n \\in \\mathbb{N}^*$.
\\begin{enumEX}[a)]{1}
\\item Tìm tất cả các số tự nhiên $n$ sao cho $P$ viết được dưới dạng hỗn số dương có phần nguyên bằng $%s$.
\\item Viết phân số $P$ dưới dạng hỗn số dương tối giản ứng với mỗi giá trị $n$ tìm được và chỉ ra hỗn số lớn nhất.
\\end{enumEX}''' % (A, q))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Để phân số $\\dfrac{%s}{n}$ viết được thành hỗn số dương có phần nguyên bằng $%s$ thì khi chia $%s$ cho $n$ phải được thương là $%s$ và số dư $r$ thỏa mãn $0 < r < n$.\\\\
Khi đó ta có: $%s \\cdot n < %s < %s \\cdot n$.\\\\
Thử các số tự nhiên $n$ phù hợp, ta thu được tập các giá trị thỏa mãn là: $n \\in \\{%s\\}$ (loại trường hợp chia hết nếu có).
\\item Thay từng giá trị $n$ tìm được vào $P$, ta viết được các hỗn số dương sau:\\\\
%s.\\\\
Vì các phân số $\\dfrac{%s}{n}$ đều dương và có cùng tử số $%s$, nên phân số ứng với mẫu $n$ nhỏ nhất ($n = %s$) có giá trị lớn nhất.\\\\
Vậy hỗn số lớn nhất là $%s\\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        A, q, A, q, q, A, q + 1, ns_str,
        ';\\\\\n'.join(rows),
        A, A, n_min, q_m, r_m, fr_max.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

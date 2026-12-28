# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang15_p4_b4_c6_ds6(self):
    # Dạng 15: Tìm số tự nhiên n để kết quả phép chia hai biểu thức phân số nhận giá trị nguyên
    while True:
        q = random.choice([2, 3, 5])
        m = random.choice([i for i in range(2, 10) if math.gcd(i, q) == 1])
        k_mult = random.choice([2, 3, 4])
        p = q * k_mult
        if math.gcd(p, m) == 1:
            K = k_mult * m
            r = random.choice([1, 2, 3])
            divs = [d for d in range(1, K + 1) if K % d == 0]
            valid_n = [d - r for d in divs if d - r >= 0]
            if 3 <= len(valid_n) <= 5:
                break

    divs_str = ',\\;'.join(str(d) for d in divs)
    valid_str = ',\\;'.join(str(v) for v in valid_n)
    eval_pairs = ',\\;'.join('n = %s \\Rightarrow E = %s' % (v, K // (v + r)) for v in valid_n)

    noidungcauhoi = ('''Cho biểu thức $E = \\dfrac{%s}{n + %s} : \\dfrac{%s}{%s}$ với $n$ là số tự nhiên ($n \\in \\mathbb{N}$).
\\begin{enumEX}[a)]{1}
\\item Thực hiện phép chia để viết biểu thức $E$ dưới dạng gọn nhất theo $n$.
\\item Tìm tất cả các số tự nhiên $n$ để $E$ nhận giá trị là một số nguyên và tính giá trị tương ứng của $E$.
\\end{enumEX}''' % (p, r, q, m))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nhân phân số bị chia với phân số nghịch đảo của số chia:\\\\
$E = \\dfrac{%s}{n + %s} \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{n + %s}$.
\\item Vì $n \\in \\mathbb{N}$ nên $n + %s \\ge %s > 0$. Để $E = \\dfrac{%s}{n + %s} \\in \\mathbb{Z}$ thì $n + %s$ phải là ước dương của $%s$:\\\\
$n + %s \\in \\text{Ư}(%s) = \\{%s\\}$.\\\\
Do $n + %s \\ge %s$ nên tìm được $n \\in \\{%s\\}$.\\\\
Khi đó các giá trị tương ứng là: $%s$.
\\end{enumEX}''' % (
        p, r, m, q, K, r,
        r, r, K, r, r, K,
        r, K, divs_str,
        r, r, valid_str, eval_pairs
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

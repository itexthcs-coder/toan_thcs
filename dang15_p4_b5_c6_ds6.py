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

def bt_dang15_p4_b5_c6_ds6(self):
    # Dạng 15: Tìm các số tự nhiên n để giá trị của m/(n+r) của số K là số nguyên dương
    while True:
        K = random.choice([4, 6, 8, 9])
        m = random.choice([i for i in [2, 3, 5] if math.gcd(i, K) == 1])
        P = K * m
        r = random.choice([1, 2, 3])
        divs = [d for d in range(1, P + 1) if P % d == 0]
        valid_n = [d - r for d in divs if d - r >= 0]
        if 3 <= len(valid_n) <= 5:
            break

    divs_str = ',\\;'.join(str(d) for d in divs)
    valid_str = ',\\;'.join(str(v) for v in valid_n)
    eval_str = ',\\;'.join('n = %s \\Rightarrow M = %s' % (v, P // (v + r)) for v in valid_n)

    noidungcauhoi = ('''Với số tự nhiên $n$ ($n \\in \\mathbb{N}$), gọi $M$ là giá trị của phân số $\\dfrac{%s}{n + %s}$ của số $%s$.
\\begin{enumEX}[a)]{1}
\\item Viết biểu thức biểu thị $M$ theo $n$ và nêu điều kiện để $M$ là số nguyên dương.
\\item Tìm tất cả các số tự nhiên $n$ sao cho $M$ nhận giá trị là số nguyên dương và liệt kê các giá trị tương ứng của $M$.
\\end{enumEX}''' % (m, r, K))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Theo quy tắc tìm giá trị phân số của một số: $M = %s \\cdot \\dfrac{%s}{n + %s} = \\dfrac{%s}{n + %s}$.\\\\
Vì $n \\in \\mathbb{N}$ nên $n + %s \\ge %s > 0$, do đó $M > 0$. Để $M$ là số nguyên dương thì $n + %s$ phải là ước dương của $%s$.
\\item Ta có $\\text{Ư}(%s) = \\{%s\\}$.\\\\
Từ $n + %s \\in \\{%s\\}$ và $n + %s \\ge %s$, suy ra $n \\in \\{%s\\}$.\\\\
Các giá trị tương ứng là: $%s$.
\\end{enumEX}''' % (
        K, m, r, P, r,
        r, r, r, P,
        P, divs_str,
        r, divs_str, r, r, valid_str,
        eval_str
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

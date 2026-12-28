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

def bt_dang11_p4_b4_c6_ds6(self):
    # Dạng 11: Tìm tập số nguyên x thỏa mãn bất đẳng thức chứa tích, thương và phân tích tính chất
    while True:
        a1 = Fraction(random.choice([-7, -5, -3]), random.choice([2, 3, 4]))
        a2 = Fraction(random.choice([3, 5, 7]), random.choice([2, 4, 5]))
        L = a1 * a2
        c1 = Fraction(random.choice([3, 5, 7]), random.choice([2, 4]))
        c2 = Fraction(random.choice([2, 3]), random.choice([3, 5, 7]))
        R = c1 / c2
        if L.denominator > 1 and R.denominator > 1:
            lo = math.floor(L) + 1
            hi = math.floor(R)
            ints = [k for k in range(lo, hi + 1) if L < k <= R]
            if 4 <= len(ints) <= 7 and any(k < 0 for k in ints):
                break

    M = random.choice([6, 10, 12])
    irr_list = [fmt_num(Fraction(k, M)) for k in ints if math.gcd(abs(k), M) == 1]
    if not irr_list:
        M = 7
        irr_list = [fmt_num(Fraction(k, M)) for k in ints if math.gcd(abs(k), M) == 1]
    ints_str = ',\\;'.join(str(k) for k in ints)

    noidungcauhoi = ('''Cho bất đẳng thức $%s \\cdot %s < x \\le %s : %s$ với $x \\in \\mathbb{Z}$.
\\begin{enumEX}[a)]{1}
\\item Thực hiện phép tính ở hai đầu mút rồi tìm tất cả các số nguyên $x$ thỏa mãn bất đẳng thức trên.
\\item Tính tổng các số nguyên $x$ tìm được và viết các phân số tối giản khác $0$ dạng $\\dfrac{x}{%s}$.
\\end{enumEX}''' % (
        fmt_num(a1), fmt_num(a2), fmt_num(c1), fmt_num(c2), M
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính giá trị hai đầu mút:\\\\
Vế trái: $%s \\cdot %s = %s$; vế phải: $%s : %s = %s \\cdot %s = %s$.\\\\
Ta có $%s < x \\le %s$ và $x \\in \\mathbb{Z}$, suy ra $x \\in \\{%s\\}$.
\\item Tổng các số nguyên $x$ tìm được là $%s$.\\\\
Các phân số $\\dfrac{x}{%s}$ khác $0$ đã tối giản (tức là $\\text{ƯCLN}(|x|, %s) = 1$) là: $%s$.
\\end{enumEX}''' % (
        fmt_num(a1), fmt_num(a2), fmt_num(L), fmt_num(c1), fmt_num(c2), fmt_num(c1), fmt_num(Fraction(1) / c2), fmt_num(R),
        fmt_num(L), fmt_num(R), ints_str,
        sum(ints), M, M, ';\\;'.join(irr_list)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

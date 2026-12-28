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

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang8_p4_b1_c7_ds6(self):
    # Dạng 8: Tìm tập hợp các số nguyên x thỏa mãn bất đẳng thức kép chứa phân số và số thập phân âm
    lo_int = -random.choice([4, 5, 6])
    hi_int = random.choice([1, 2, 3])
    # lo_bound = lo_int - 0.25 or -0.75 -> -(abs(lo_int)*4 + 1) / 4
    n_lo = lo_int * 4 - random.choice([1, 3])
    v_lo_100 = n_lo * 25
    s_lo = _fmt_dec_int_p10(v_lo_100, 2)

    # hi_bound = hi_int + 0.4 or +0.6 -> (hi_int*5 + 2) / 5 or decimal
    v_hi_10 = hi_int * 10 + random.choice([3, 6, 8])
    s_hi = _fmt_dec_int_p10(v_hi_10, 1)

    ints = list(range(lo_int, hi_int + 1))
    neg_ints = [v for v in ints if v < 0]
    pos_ints = [v for v in ints if v > 0]

    noidungcauhoi = ('''Cho bất đẳng thức kép $\\dfrac{%s}{4} < x < %s$ với $x$ là số nguyên.
\\begin{enumEX}[a)]{1}
\\item Đổi phân số $\\dfrac{%s}{4}$ sang số thập phân rồi liệt kê tất cả các số nguyên $x$ thỏa mãn bất đẳng thức trên.
\\item Trong các số nguyên tìm được, hãy chỉ ra số nguyên âm lớn nhất và số nguyên âm nhỏ nhất.
\\end{enumEX}''' % (n_lo, s_hi, n_lo))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta có $\\dfrac{%s}{4} = \\dfrac{%s}{100} = %s$. Bất đẳng thức trở thành $%s < x < %s$.\\\\
Các số nguyên $x$ thỏa mãn là: $%s$ (gồm %s số nguyên âm, số $0$ và %s số nguyên dương).
\\item Trong các số nguyên âm là $%s$, số nguyên âm nhỏ nhất là $%s$ và số nguyên âm lớn nhất là $-1$.
\\end{enumEX}''' % (
        n_lo, v_lo_100, s_lo, s_lo, s_hi,
        ';\\;'.join(str(v) for v in ints), len(neg_ints), len(pos_ints),
        ';\\;'.join(str(v) for v in neg_ints), neg_ints[0]
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

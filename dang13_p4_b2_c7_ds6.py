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

def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang13_p4_b2_c7_ds6(self):
    # Dạng 13: Tìm tập số nguyên n thỏa mãn bất đẳng thức kép hai vế là biểu thức thập phân, rồi tính tổng
    a = -Fraction(random.choice([15, 25]), 10)
    b = Fraction(random.choice([16, 22]), 10)
    c = Fraction(random.choice([4, 8]), 10)
    L = a * b - c

    d = Fraction(random.choice([12, 18, 24]), 10)
    e = -Fraction(random.choice([4, 5, 6]), 10)
    f = Fraction(random.choice([55, 65]), 10)
    R = d / e + f

    ints = [k for k in range(-30, 30) if L < k < R]
    sum_i = sum(ints)

    noidungcauhoi = ('''Cho bất đẳng thức kép $(%s) \\cdot %s - %s < n < %s : (%s) + %s$ với $n$ là số nguyên.
\\begin{enumEX}[a)]{1}
\\item Tính giá trị của hai biểu thức ở vế trái và vế phải.
\\item Liệt kê tất cả các số nguyên $n$ thỏa mãn bất đẳng thức trên rồi tính tổng của chúng.
\\end{enumEX}''' % (_fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d), _fmt_dec(e), _fmt_dec(f)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính hai vế:\\\\
Vế trái: $(%s) \\cdot %s - %s = %s - %s = %s$.\\\\
Vế phải: $%s : (%s) + %s = %s + %s = %s$.
\\item Bất đẳng thức trở thành $%s < n < %s$.\\\\
Các số nguyên $n$ thỏa mãn là: $%s$.\\\\
Tổng các số nguyên tìm được bằng $%s$.
\\end{enumEX}''' % (
        _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(a * b), _fmt_dec(c), _fmt_dec(L),
        _fmt_dec(d), _fmt_dec(e), _fmt_dec(f), _fmt_dec(d / e), _fmt_dec(f), _fmt_dec(R),
        _fmt_dec(L), _fmt_dec(R), ';\\;'.join(str(v) for v in ints), sum_i
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

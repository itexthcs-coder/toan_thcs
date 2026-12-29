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

def bt_dang15_p4_b2_c7_ds6(self):
    # Dạng 15: Chứng minh biểu thức chứa x có hệ số thập phân không phụ thuộc vào giá trị của x
    a = Fraction(random.choice([12, 15, 25]), 10)
    b = Fraction(random.choice([14, 24, 32]), 10)
    c = Fraction(random.choice([4, 5, 8]), 10)
    d = Fraction(random.choice([15, 25]), 10)
    k = a - c
    # P = a*(x - b) - c*(x + d) - k*x = (a - c - k)x - (a*b + c*d) = -(a*b + c*d)
    const_val = -(a * b + c * d)
    x_test = -Fraction(random.choice([34, 48]), 10)

    noidungcauhoi = ('''Cho biểu thức $P = %s \\cdot (x - %s) - %s \\cdot (x + %s) - %s \\cdot x$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn biểu thức $P$ để chứng minh giá trị của $P$ không phụ thuộc vào biến $x$.
\\item Không cần thay số trực tiếp vào biểu thức ban đầu, hãy nêu giá trị của $P$ tại $x = %s$.
\\end{enumEX}''' % (_fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d), _fmt_dec(k), _fmt_dec(x_test)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Áp dụng tính chất phân phối và bỏ ngoặc:\\\\
$P = %sx - %s \\cdot %s - %sx - %s \\cdot %s - %sx$\\\\
$= (%s - %s - %s)x - (%s + %s) = 0 \\cdot x - %s = %s$.\\\\
Vì kết quả chỉ là hằng số $%s$ nên giá trị của $P$ không phụ thuộc vào giá trị của biến $x$.
\\item Tại $x = %s$, giá trị của biểu thức $P$ vẫn luôn bằng $%s$.
\\end{enumEX}''' % (
        _fmt_dec(a), _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(c), _fmt_dec(d), _fmt_dec(k),
        _fmt_dec(a), _fmt_dec(c), _fmt_dec(k), _fmt_dec(a * b), _fmt_dec(c * d), _fmt_dec(a * b + c * d), _fmt_dec(const_val),
        _fmt_dec(const_val), _fmt_dec(x_test), _fmt_dec(const_val)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

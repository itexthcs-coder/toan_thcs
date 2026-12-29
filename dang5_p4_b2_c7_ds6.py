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

def bt_dang5_p4_b2_c7_ds6(self):
    # Dạng 5: Tính hợp lý biểu thức bằng tính chất phân phối của phép nhân (như VD4b & Bài 7.8b)
    k = Fraction(random.choice([24, 26, 35, 42]), 10)
    m = random.choice([3, 4, 5])
    a1 = Fraction(random.choice([1153, 1245]), 1000)
    s_den = Fraction(random.choice([24, 26, 35, 42]), 10)
    if k == Fraction(24, 10):
        b1 = Fraction(2400, 1000) - a1
    elif k == Fraction(26, 10):
        b1 = Fraction(2600, 1000) - a1
    elif k == Fraction(35, 10):
        b1 = Fraction(3500, 1000) - a1
    else:
        b1 = Fraction(4200, 1000) - a1
    ans1 = (k - k * m) / (a1 + b1)

    c2 = Fraction(random.choice([4, 5, 8]), 1)
    x2 = Fraction(random.choice([286, 342, 415]), 100)
    y2 = Fraction(10, 1) - x2
    d2 = Fraction(random.choice([601, 512]), 100)
    e2 = Fraction(5, 1)
    f2 = Fraction(random.choice([2, 3]), 1)
    ans2 = x2 * c2 + y2 * c2 - d2 * e2 + f2 ** 2

    noidungcauhoi = ('''Tính hợp lý giá trị của các biểu thức sau:
\\begin{enumEX}[a)]{1}
\\item $M = (%s - %s \\cdot %s) : (%s + %s)$.
\\item $N = %s \\cdot %s + %s \\cdot %s - %s \\cdot %s + %s^2$.
\\end{enumEX}''' % (
        _fmt_dec(k), _fmt_dec(k), m, _fmt_dec(a1), _fmt_dec(b1),
        _fmt_dec(x2), _fmt_dec(c2), _fmt_dec(y2), _fmt_dec(c2), _fmt_dec(d2), _fmt_dec(e2), _fmt_dec(f2)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đặt thừa số chung ở số bị chia và tính tổng ở số chia:\\\\
$M = [%s \\cdot (1 - %s)] : %s = [%s \\cdot (%s)] : %s = %s$.
\\item Đặt thừa số chung ở hai hạng tử đầu và tính đúng thứ tự:\\\\
$N = (%s + %s) \\cdot %s - %s + %s = 10 \\cdot %s - %s + %s = %s - %s + %s = %s$.
\\end{enumEX}''' % (
        _fmt_dec(k), m, _fmt_dec(k), _fmt_dec(k), 1 - m, _fmt_dec(k), _fmt_dec(ans1),
        _fmt_dec(x2), _fmt_dec(y2), _fmt_dec(c2), _fmt_dec(d2 * e2), _fmt_dec(f2 ** 2),
        _fmt_dec(c2), _fmt_dec(d2 * e2), _fmt_dec(f2 ** 2),
        _fmt_dec(10 * c2), _fmt_dec(d2 * e2), _fmt_dec(f2 ** 2), _fmt_dec(ans2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

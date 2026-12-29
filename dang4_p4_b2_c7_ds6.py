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

def bt_dang4_p4_b2_c7_ds6(self):
    # Dạng 4: Tính hợp lý hai biểu thức cộng trừ nhiều số thập phân dùng giao hoán, kết hợp, dấu ngoặc
    a1 = Fraction(random.choice([345, 435, 525]), 100)
    s1 = Fraction(random.choice([10, 12]), 1)
    a3 = s1 - a1
    a2 = Fraction(random.choice([57, 68, 74]), 10)
    ans1 = a1 - a2 + a3

    b1 = Fraction(random.choice([1264, 1438]), 100)
    b2 = Fraction(random.choice([425, 535]), 100)
    sb_tot = Fraction(random.choice([10, 12]), 1)
    b3 = sb_tot - b2
    b4 = Fraction(random.choice([264, 438]), 100)
    if b1 == Fraction(1264, 100):
        b4 = Fraction(264, 100)
    else:
        b4 = Fraction(438, 100)
    # Expr 2: b1 - (b2 + b4) - b3 = (b1 - b4) - (b2 + b3)
    ans2 = (b1 - b4) - (b2 + b3)

    noidungcauhoi = ('''Tính một cách hợp lý giá trị của các biểu thức sau:
\\begin{enumEX}[a)]{1}
\\item $A = %s - %s + %s$.
\\item $B = %s - (%s + %s) - %s$.
\\end{enumEX}''' % (_fmt_dec(a1), _fmt_dec(a2), _fmt_dec(a3), _fmt_dec(b1), _fmt_dec(b2), _fmt_dec(b4), _fmt_dec(b3)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nhóm hai số hạng bù tròn nguyên:\\\\
$A = (%s + %s) - %s = %s - %s = %s$.
\\item Bỏ dấu ngoặc rồi nhóm hợp lý:\\\\
$B = %s - %s - %s - %s = (%s - %s) - (%s + %s) = %s - %s = %s$.
\\end{enumEX}''' % (
        _fmt_dec(a1), _fmt_dec(a3), _fmt_dec(a2), _fmt_dec(s1), _fmt_dec(a2), _fmt_dec(ans1),
        _fmt_dec(b1), _fmt_dec(b2), _fmt_dec(b4), _fmt_dec(b3),
        _fmt_dec(b1), _fmt_dec(b4), _fmt_dec(b2), _fmt_dec(b3),
        _fmt_dec(b1 - b4), _fmt_dec(sb_tot), _fmt_dec(ans2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

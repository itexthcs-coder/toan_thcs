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

def bt_dang6_p4_b2_c7_ds6(self):
    # Dạng 6: Tính giá trị biểu thức hỗn hợp chứa ngoặc vuông, ngoặc tròn, lũy thừa và phép chia 0,1; 0,2
    a1 = Fraction(random.choice([18, 21, 24]), 1)
    c1 = Fraction(random.choice([3, 4, 5]), 1)
    x1 = -Fraction(random.choice([22, 32]), 10)
    y1 = Fraction(random.choice([38, 48]), 10)
    # P1 = a1 * 0,1 - [c1 - (x1 - y1)] : 0,1
    ans1 = a1 * Fraction(1, 10) - (c1 - (x1 - y1)) / Fraction(1, 10)

    a2 = Fraction(random.choice([25, 35]), 10)
    b2 = Fraction(random.choice([41, 52]), 10)
    c2 = Fraction(random.choice([2, 3]), 1)
    d2 = Fraction(random.choice([42, 64]), 10)
    # P2 = a2 * (b2 - c2 - 2,5 + 2 * d2) + d2 : 2
    in2 = b2 - c2 - Fraction(25, 10) + 2 * d2
    ans2 = a2 * in2 + d2 / 2

    noidungcauhoi = ('''Tính giá trị của các biểu thức sau theo đúng thứ tự thực hiện phép tính:
\\begin{enumEX}[a)]{1}
\\item $P = %s \\cdot 0,1 - [%s - (%s - %s)] : 0,1$.
\\item $Q = %s \\cdot (%s - %s - 2,5 + 2 \\cdot %s) + %s : 2$.
\\end{enumEX}''' % (
        _fmt_dec(a1), _fmt_dec(c1), _fmt_dec(x1), _fmt_dec(y1),
        _fmt_dec(a2), _fmt_dec(b2), _fmt_dec(c2), _fmt_dec(d2), _fmt_dec(d2)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Thực hiện trong ngoặc tròn, ngoặc vuông rồi nhân chia trước cộng trừ sau:\\\\
$P = %s - [%s - (%s)] : 0,1 = %s - %s : 0,1 = %s - %s = %s$.
\\item Thực hiện trong ngoặc tròn trước rồi nhân, chia và cộng:\\\\
$Q = %s \\cdot (%s - %s - 2,5 + %s) + %s = %s \\cdot %s + %s = %s + %s = %s$.
\\end{enumEX}''' % (
        _fmt_dec(a1 * Fraction(1, 10)), _fmt_dec(c1), _fmt_dec(x1 - y1),
        _fmt_dec(a1 * Fraction(1, 10)), _fmt_dec(c1 - (x1 - y1)),
        _fmt_dec(a1 * Fraction(1, 10)), _fmt_dec((c1 - (x1 - y1)) * 10), _fmt_dec(ans1),
        _fmt_dec(a2), _fmt_dec(b2), _fmt_dec(c2), _fmt_dec(2 * d2), _fmt_dec(d2 / 2),
        _fmt_dec(a2), _fmt_dec(in2), _fmt_dec(d2 / 2), _fmt_dec(a2 * in2), _fmt_dec(d2 / 2), _fmt_dec(ans2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

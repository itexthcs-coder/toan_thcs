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

def bt_dang9_p4_b2_c7_ds6(self):
    # Dạng 9: Giải hai phương trình tìm x dạng đặt thừa số chung và dạng tích bằng 0
    a1 = -Fraction(random.choice([12, 16, 24]), 10)
    b1 = Fraction(random.choice([8, 14, 16]), 10)
    c1 = Fraction(random.choice([15, 25]), 10)
    x1 = -Fraction(random.choice([15, 25, 35]), 10)
    d1 = (a1 - b1 + c1) * x1

    m2 = Fraction(random.choice([25, 35, 45]), 10)
    n2 = Fraction(random.choice([4, 5, 8]), 10)
    x2_b = -Fraction(random.choice([2, 3, 4]), 1)
    p2 = -n2 * x2_b

    noidungcauhoi = ('''Tìm $x$, biết:
\\begin{enumEX}[a)]{1}
\\item $(%s)x - %sx + %sx = %s$.
\\item $(x - %s)(%sx + %s) = 0$.
\\end{enumEX}''' % (_fmt_dec(a1), _fmt_dec(b1), _fmt_dec(c1), _fmt_dec(d1), _fmt_dec(m2), _fmt_dec(n2), _fmt_dec(p2)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đặt $x$ làm thừa số chung: $(%s - %s + %s)x = %s \\Rightarrow (%s)x = %s$.\\\\
Suy ra $x = %s : (%s) = %s$.
\\item Một tích bằng $0$ khi ít nhất một thừa số bằng $0$:\\\\
• $x - %s = 0 \\Rightarrow x = %s$;\\\\
• $%sx + %s = 0 \\Rightarrow %sx = -%s \\Rightarrow x = %s$.\\\\
Vậy $x \\in \\{%s;\\;%s\\}$.
\\end{enumEX}''' % (
        _fmt_dec(a1), _fmt_dec(b1), _fmt_dec(c1), _fmt_dec(d1), _fmt_dec(a1 - b1 + c1), _fmt_dec(d1),
        _fmt_dec(d1), _fmt_dec(a1 - b1 + c1), _fmt_dec(x1),
        _fmt_dec(m2), _fmt_dec(m2),
        _fmt_dec(n2), _fmt_dec(p2), _fmt_dec(n2), _fmt_dec(p2), _fmt_dec(x2_b),
        _fmt_dec(x2_b), _fmt_dec(m2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

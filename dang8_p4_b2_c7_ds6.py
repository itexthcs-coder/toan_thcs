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

def bt_dang8_p4_b2_c7_ds6(self):
    # Dạng 8: Giải hai phương trình tìm x dạng hai bước với hệ số thập phân âm
    a1 = Fraction(random.choice([4, 5, 8]), 10)
    x1 = -Fraction(random.choice([15, 25, 35]), 10)
    b1 = Fraction(random.choice([12, 18, 24]), 10)
    c1 = a1 * x1 + b1

    d2 = Fraction(random.choice([35, 45, 55]), 10)
    e2 = -Fraction(random.choice([4, 5, 6]), 10)
    x2 = Fraction(random.choice([12, 18, 24]), 10)
    f2 = d2 - (x2 / e2)

    noidungcauhoi = ('''Tìm $x$, biết:
\\begin{enumEX}[a)]{1}
\\item $%s \\cdot x + %s = %s$.
\\item $%s - x : (%s) = %s$.
\\end{enumEX}''' % (_fmt_dec(a1), _fmt_dec(b1), _fmt_dec(c1), _fmt_dec(d2), _fmt_dec(e2), _fmt_dec(f2)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Từ $%s \\cdot x + %s = %s$, suy ra $%s \\cdot x = %s - %s = %s$.\\\\
Do đó $x = (%s) : %s = %s$.
\\item Từ $%s - x : (%s) = %s$, suy ra $x : (%s) = %s - %s = %s$.\\\\
Do đó $x = (%s) \\cdot (%s) = %s$.
\\end{enumEX}''' % (
        _fmt_dec(a1), _fmt_dec(b1), _fmt_dec(c1), _fmt_dec(a1), _fmt_dec(c1), _fmt_dec(b1), _fmt_dec(c1 - b1),
        _fmt_dec(c1 - b1), _fmt_dec(a1), _fmt_dec(x1),
        _fmt_dec(d2), _fmt_dec(e2), _fmt_dec(f2), _fmt_dec(e2), _fmt_dec(d2), _fmt_dec(f2), _fmt_dec(d2 - f2),
        _fmt_dec(d2 - f2), _fmt_dec(e2), _fmt_dec(x2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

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

def bt_dang11_p4_b2_c7_ds6(self):
    # Dạng 11: Tìm hai số thập phân x, y biết tổng S và tỉ số k (có kết quả âm) rồi kiểm chứng
    y = -Fraction(random.choice([15, 24, 35]), 10)
    k = Fraction(random.choice([2, 3, 4]), 1)
    x = k * y
    S = x + y

    noidungcauhoi = ('''Tìm hai số thập phân $x$ và $y$ thỏa mãn $x + y = %s$ và $x = %s \\cdot y$.
\\begin{enumEX}[a)]{1}
\\item Tìm giá trị của $x$ và $y$.
\\item Kiểm chứng lại kết quả bằng cách tính thương $x : y$ và tổng $x + y$.
\\end{enumEX}''' % (_fmt_dec(S), k))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Thay $x = %s \\cdot y$ vào $x + y = %s$, ta được $(%s + 1) \\cdot y = %s \\Rightarrow %s \\cdot y = %s$.\\\\
Suy ra $y = (%s) : %s = %s$, và $x = %s \\cdot (%s) = %s$.
\\item Kiểm chứng: $x : y = (%s) : (%s) = %s$ và $x + y = (%s) + (%s) = %s$ (đúng với đề bài).
\\end{enumEX}''' % (
        k, _fmt_dec(S), k, _fmt_dec(S), k + 1, _fmt_dec(S),
        _fmt_dec(S), k + 1, _fmt_dec(y), k, _fmt_dec(y), _fmt_dec(x),
        _fmt_dec(x), _fmt_dec(y), k, _fmt_dec(x), _fmt_dec(y), _fmt_dec(S)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

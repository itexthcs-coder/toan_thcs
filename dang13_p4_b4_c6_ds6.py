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

def bt_dang13_p4_b4_c6_ds6(self):
    # Dạng 13: Chứng minh biểu thức phân số chứa x (x != 0) không phụ thuộc vào giá trị của x
    while True:
        a = Fraction(random.choice([2, 3, 4, 5]), random.choice([3, 5, 7]))
        b = Fraction(random.choice([3, 4, 5]), random.choice([2, 7, 9]))
        c = Fraction(random.choice([1, 2, 3]), random.choice([4, 5, 6]))
        if a.denominator > 1 and b.denominator > 1 and c.denominator > 1:
            const_prod = a * b
            M = const_prod - c
            if M != 0 and M.denominator > 1:
                break

    noidungcauhoi = ('''Cho biểu thức $M = \\left(%s : x\\right) \\cdot \\left(x \\cdot %s\\right) - %s$ với $x \\in \\mathbb{Q}$ và $x \\neq 0$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng giá trị của biểu thức $M$ không phụ thuộc vào giá trị của biến $x$.
\\item Tìm phân số nghịch đảo của $M$.
\\end{enumEX}''' % (fmt_num(a), fmt_num(b), fmt_num(c)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Với $x \\neq 0$, đổi phép chia cho $x$ thành phép nhân với phân số nghịch đảo $\\dfrac{1}{x}$ rồi áp dụng tính chất giao hoán và kết hợp:\\\\
$M = \\left(%s \\cdot \\dfrac{1}{x}\\right) \\cdot \\left(x \\cdot %s\\right) - %s = \\left(%s \\cdot %s\\right) \\cdot \\left(\\dfrac{1}{x} \\cdot x\\right) - %s = %s \\cdot 1 - %s = %s$.\\\\
Vì kết quả $M = %s$ là một hằng số nên giá trị của $M$ không phụ thuộc vào $x$.
\\item Phân số nghịch đảo của $M = %s$ là $%s$.
\\end{enumEX}''' % (
        fmt_num(a), fmt_num(b), fmt_num(c),
        fmt_num(a), fmt_num(b), fmt_num(c), fmt_num(const_prod), fmt_num(c), fmt_num(M),
        fmt_num(M), fmt_num(M), fmt_num(Fraction(1) / M)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

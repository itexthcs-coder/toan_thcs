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

def bt_dang9_p4_b4_c6_ds6(self):
    # Dạng 9: Nhân và chia các hỗn số dương, đổi kết quả sang phân số tối giản và hỗn số dương
    while True:
        q1 = random.choice([1, 2, 3])
        b1 = random.choice([3, 4, 5])
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        q2 = random.choice([1, 2])
        b2 = random.choice([2, 3, 5])
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(q1 * b1 + r1, b1)
        f2 = Fraction(q2 * b2 + r2, b2)
        prod = f1 * f2
        quot = f1 / f2
        if f1 > f2 and prod.denominator > 1 and quot.denominator > 1:
            break

    h1 = '%s\\dfrac{%s}{%s}' % (q1, r1, b1)
    h2 = '%s\\dfrac{%s}{%s}' % (q2, r2, b2)

    noidungcauhoi = ('''Cho hai hỗn số dương $A = %s$ và $B = %s$.
\\begin{enumEX}[a)]{1}
\\item Đổi $A$ và $B$ ra phân số, rồi tính tích $A \\cdot B$ (viết kết quả dưới dạng phân số tối giản và hỗn số dương).
\\item Tính thương $A : B$ (viết kết quả dưới dạng phân số tối giản và hỗn số dương).
\\end{enumEX}''' % (h1, h2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi các hỗn số dương ra phân số:\\\\
$A = \\dfrac{%s \\cdot %s + %s}{%s} = %s$; $B = \\dfrac{%s \\cdot %s + %s}{%s} = %s$.\\\\
Tích là: $A \\cdot B = %s \\cdot %s = %s = %s$.
\\item Thương là:\\\\
$A : B = %s : %s = %s \\cdot %s = %s = %s$.
\\end{enumEX}''' % (
        q1, b1, r1, b1, fmt_num(f1), q2, b2, r2, b2, fmt_num(f2),
        fmt_num(f1), fmt_num(f2), fmt_num(prod), _fmt_mixed(prod),
        fmt_num(f1), fmt_num(f2), fmt_num(f1), fmt_num(Fraction(1) / f2), fmt_num(quot), _fmt_mixed(quot)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

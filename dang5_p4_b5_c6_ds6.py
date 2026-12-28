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

def bt_dang5_p4_b5_c6_ds6(self):
    # Dạng 5: Tính hợp lý biểu thức ôn tập chương VI (mở rộng Bài 6.39 và 6.45)
    while True:
        m = random.choice([11, 13, 14, 17])
        k = random.choice([i for i in [9, 13, 15, 19] if i != m])
        a1 = random.choice([-5, -3, -2])
        a2 = -2 * m - a1
        b1 = random.choice([2, 3, 4])
        b2 = k - b1
        if math.gcd(abs(a1), m) == 1 and math.gcd(abs(a2), m) == 1 and math.gcd(b1, k) == 1 and math.gcd(abs(b2), k) == 1:
            resA = Fraction(a1 + a2, m) + Fraction(b1 + b2, k)
            break

    while True:
        fa = Fraction(random.choice([4, 5, 7]), random.choice([3, 6, 13]))
        p = random.choice([15, 25])
        u1 = random.choice([i for i in range(4, 12) if math.gcd(i, p) == 1])
        u2 = 2 * p + u1
        if fa.denominator > 1 and math.gcd(u2, p) == 1:
            resB = fa * Fraction(u1 + u2 - u1, p)
            break

    noidungcauhoi = ('''Tính một cách hợp lý giá trị của các biểu thức sau:
\\begin{enumEX}[a)]{1}
\\item $A = %s + %s + %s + %s$.
\\item $B = %s \\cdot %s + %s \\cdot %s - %s \\cdot %s$.
\\end{enumEX}''' % (
        fmt_num(Fraction(a1, m)), fmt_num(Fraction(b1, k)), fmt_num(Fraction(a2, m)), fmt_num(Fraction(b2, k)),
        fmt_num(fa), fmt_num(Fraction(u1, p)), fmt_num(fa), fmt_num(Fraction(u2, p)), fmt_num(fa), fmt_num(Fraction(u1, p))
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Áp dụng tính chất giao hoán và kết hợp để nhóm các phân số cùng mẫu:\\\\
$A = \\left(%s + %s\\right) + \\left(%s + %s\\right) = -2 + 1 = %s$.
\\item Áp dụng tính chất phân phối của phép nhân đối với phép cộng và phép trừ:\\\\
$B = %s \\cdot \\left(%s + %s - %s\\right) = %s \\cdot 2 = %s$.
\\end{enumEX}''' % (
        fmt_num(Fraction(a1, m)), fmt_num(Fraction(a2, m)), fmt_num(Fraction(b1, k)), fmt_num(Fraction(b2, k)), fmt_num(resA),
        fmt_num(fa), fmt_num(Fraction(u1, p)), fmt_num(Fraction(u2, p)), fmt_num(Fraction(u1, p)), fmt_num(fa), fmt_num(resB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

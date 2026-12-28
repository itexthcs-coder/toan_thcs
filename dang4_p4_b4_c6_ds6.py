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

def bt_dang4_p4_b4_c6_ds6(self):
    # Dạng 4: Tính hợp lý biểu thức tích nhiều phân số bằng giao hoán, kết hợp và số 1
    while True:
        a = random.choice([7, 11, 13, 17, 19])
        b = random.choice([i for i in [4, 5, 6, 8, 9] if math.gcd(a, i) == 1])
        c = random.choice([3, 5, 7, 11])
        d = random.choice([i for i in [8, 9, 10, 14, 15] if i != a and math.gcd(c, i) == 1])
        k = random.choice([2, 3])
        if math.gcd(k, a) == 1 and math.gcd(k, d) == 1:
            break

    f1 = Fraction(-a, b)
    f2 = Fraction(c, d)
    f3 = Fraction(-b, a)
    f4 = Fraction(-d, k * c)
    ansA = (f1 * f3) * (f2 * f4)

    # Part B: product of 5 terms including negative mixed number / fraction canceling to +/- simple fraction
    p1 = random.choice([5, 7, 11])
    q1 = random.choice([i for i in [3, 4, 8] if math.gcd(p1, i) == 1])
    r1 = random.choice([2, 3, 5])
    s1 = random.choice([i for i in [7, 9, 11, 13] if math.gcd(r1, i) == 1])
    b1 = Fraction(p1, q1)
    b2 = Fraction(-r1, s1)
    b3 = Fraction(q1, p1)
    b4 = Fraction(s1, r1)
    b5 = Fraction(random.choice([-3, -2, 2, 3]), random.choice([5, 7]))
    ansB = (b1 * b3) * (b2 * b4) * b5

    noidungcauhoi = ('''Tính một cách hợp lý giá trị của các biểu thức sau:
\\begin{enumEX}[a)]{1}
\\item $A = %s \\cdot %s \\cdot %s \\cdot %s$.
\\item $B = %s \\cdot %s \\cdot %s \\cdot %s \\cdot %s$.
\\end{enumEX}''' % (
        fmt_num(f1), fmt_num(f2), fmt_num(f3), fmt_num(f4),
        fmt_num(b1), fmt_num(b2), fmt_num(b3), fmt_num(b4), fmt_num(b5)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Áp dụng tính chất giao hoán và tính chất kết hợp của phép nhân phân số:\\\\
$A = \\left(%s \\cdot %s\\right) \\cdot \\left(%s \\cdot %s\\right) = 1 \\cdot %s = %s$.
\\item Nhóm các cặp phân số nghịch đảo hoặc đối nghịch đảo lại với nhau:\\\\
$B = \\left(%s \\cdot %s\\right) \\cdot \\left(%s \\cdot %s\\right) \\cdot %s = 1 \\cdot (-1) \\cdot %s = %s$.
\\end{enumEX}''' % (
        fmt_num(f1), fmt_num(f3), fmt_num(f2), fmt_num(f4), fmt_num(f2 * f4), fmt_num(ansA),
        fmt_num(b1), fmt_num(b3), fmt_num(b2), fmt_num(b4), fmt_num(b5), fmt_num(b5), fmt_num(ansB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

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

def bt_dang7_p4_b5_c6_ds6(self):
    # Dạng 7: Giải phương trình tìm x có dạng tổng hoặc hiệu của x với giá trị phân số của nó
    while True:
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        a1 = Fraction(random.choice([-5, -3, 3, 5, 7]), random.choice([4, 6, 8]))
        c1 = 1 + f1
        xA = a1 / c1

        f2 = Fraction(random.choice([3, 4, 5]), random.choice([4, 5, 6]))
        f3 = Fraction(random.choice([1, 2]), random.choice([3, 5]))
        c2 = f2 - f3
        if c2 == 0:
            continue
        q2 = random.choice([1, 2])
        k2 = random.choice([2, 3, 4])
        r2 = random.choice([i for i in range(1, k2) if math.gcd(i, k2) == 1])
        H2 = Fraction(q2 * k2 + r2, k2)
        xB = H2 / c2
        if f1.denominator > 1 and f2.denominator > 1 and f3.denominator > 1 and xA.denominator > 1 and xB.denominator > 1:
            break

    h2_tex = '%s\\dfrac{%s}{%s}' % (q2, r2, k2)
    noidungcauhoi = ('''Tìm $x$, biết:
\\begin{enumEX}[a)]{1}
\\item $x + %s x = %s$.
\\item $%s x - %s x = %s$.
\\end{enumEX}''' % (
        fmt_num(f1), fmt_num(a1),
        fmt_num(f2), fmt_num(f3), h2_tex
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đặt $x$ làm thừa số chung:\\\\
$\\left(1 + %s\\right) x = %s \\Rightarrow %s x = %s$.\\\\
Suy ra $x = %s : %s = %s$.
\\item Đổi hỗn số $%s = %s$ và đặt $x$ làm thừa số chung:\\\\
$\\left(%s - %s\\right) x = %s \\Rightarrow %s x = %s$.\\\\
Suy ra $x = %s : %s = %s$.
\\end{enumEX}''' % (
        fmt_num(f1), fmt_num(a1), fmt_num(c1), fmt_num(a1),
        fmt_num(a1), fmt_num(c1), fmt_num(xA),
        h2_tex, fmt_num(H2),
        fmt_num(f2), fmt_num(f3), fmt_num(H2), fmt_num(c2), fmt_num(H2),
        fmt_num(H2), fmt_num(c2), fmt_num(xB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

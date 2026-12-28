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

def bt_dang2_p4_b5_c6_ds6(self):
    # Dạng 2: Tính tổng và hiệu hai giá trị phân số của cùng một số M bằng hai cách
    while True:
        f1 = Fraction(random.choice([3, 4, 5]), random.choice([4, 6, 7]))
        f2 = Fraction(random.choice([1, 2, 3]), random.choice([4, 5, 6]))
        if f1.denominator > 1 and f2.denominator > 1 and f1 > f2:
            M = math.lcm(f1.denominator, f2.denominator) * random.choice([2, 3])
            if 20 <= M <= 120:
                break

    v1 = M * f1
    v2 = M * f2
    res_add = v1 + v2
    res_sub = v1 - v2

    noidungcauhoi = ('''Cho số $M = %s$. Hãy tính giá trị của các biểu thức sau bằng hai cách khác nhau rồi đối chiếu kết quả:
\\begin{enumEX}[a)]{1}
\\item $A = \\left(%s \\text{ của } %s\\right) + \\left(%s \\text{ của } %s\\right)$.
\\item $B = \\left(%s \\text{ của } %s\\right) - \\left(%s \\text{ của } %s\\right)$.
\\end{enumEX}''' % (
        M, fmt_num(f1), M, fmt_num(f2), M,
        fmt_num(f1), M, fmt_num(f2), M
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item \\textit{Cách 1:} $%s$ của $%s$ là $%s$; $%s$ của $%s$ là $%s$. Suy ra $A = %s + %s = %s$.\\\\
\\textit{Cách 2 (Tính chất phân phối):} $A = %s \\cdot %s + %s \\cdot %s = %s \\cdot \\left(%s + %s\\right) = %s \\cdot %s = %s$.\\\\
Cả hai cách đều cho kết quả $A = %s$.
\\item \\textit{Cách 1:} $B = %s - %s = %s$.\\\\
\\textit{Cách 2:} $B = %s \\cdot \\left(%s - %s\\right) = %s \\cdot %s = %s$.\\\\
Cả hai cách đều cho kết quả $B = %s$.
\\end{enumEX}''' % (
        fmt_num(f1), M, fmt_num(v1), fmt_num(f2), M, fmt_num(v2), fmt_num(v1), fmt_num(v2), fmt_num(res_add),
        M, fmt_num(f1), M, fmt_num(f2), M, fmt_num(f1), fmt_num(f2), M, fmt_num(f1 + f2), fmt_num(res_add), fmt_num(res_add),
        fmt_num(v1), fmt_num(v2), fmt_num(res_sub),
        M, fmt_num(f1), fmt_num(f2), M, fmt_num(f1 - f2), fmt_num(res_sub), fmt_num(res_sub)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

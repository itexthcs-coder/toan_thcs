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

def bt_dang3_p4_b5_c6_ds6(self):
    # Dạng 3: Giải bài toán ngược nhiều bước tìm hai số x, y từ quan hệ phân số
    while True:
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        b1 = f1.numerator * random.choice([5, 6, 8, 10])
        x_val = b1 / f1
        f2 = Fraction(random.choice([2, 3, 4]), random.choice([3, 5]))
        f_link = Fraction(random.choice([2, 3, 5]), random.choice([4, 6, 8]))
        rhs_y = x_val * f_link
        y_val = rhs_y / f2
        if f1 != f2 and f1.denominator > 1 and f2.denominator > 1 and f_link.denominator > 1 and x_val != y_val:
            break

    noidungcauhoi = ('''Cho hai số $x$ và $y$ thỏa mãn đồng thời hai điều kiện: $%s$ của $x$ bằng $%s$, còn $%s$ của $y$ bằng $%s$ của $x$.
\\begin{enumEX}[a)]{1}
\\item Tìm các số $x$ và $y$.
\\item Tính tổng $x + y$ và tỉ số $x : y$.
\\end{enumEX}''' % (
        fmt_num(f1), b1, fmt_num(f2), fmt_num(f_link)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Vì $%s$ của $x$ bằng $%s$ nên $x = %s : %s = %s$.\\\\
Giá trị $%s$ của $x$ là: $%s \\cdot %s = %s$.\\\\
Vì $%s$ của $y$ bằng $%s$ nên $y = %s : %s = %s$.
\\item Tổng và tỉ số của hai số tìm được là:\\\\
$x + y = %s + %s = %s$;\\\\
$x : y = %s : %s = %s$.
\\end{enumEX}''' % (
        fmt_num(f1), b1, b1, fmt_num(f1), fmt_num(x_val),
        fmt_num(f_link), fmt_num(x_val), fmt_num(f_link), fmt_num(rhs_y),
        fmt_num(f2), fmt_num(rhs_y), fmt_num(rhs_y), fmt_num(f2), fmt_num(y_val),
        fmt_num(x_val), fmt_num(y_val), fmt_num(x_val + y_val),
        fmt_num(x_val), fmt_num(y_val), fmt_num(x_val / y_val)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

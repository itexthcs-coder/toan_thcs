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

def bt_dang6_p4_b5_c6_ds6(self):
    # Dạng 6: Rút gọn biểu thức theo b rồi tính giá trị tại b và tìm ngược b khi biết B (6.40 & LT VD1)
    while True:
        f1 = Fraction(1, random.choice([2, 3, 4]))
        f2 = Fraction(random.choice([1, 2]), random.choice([5, 6, 9]))
        f3_inv = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
        f3 = Fraction(1) / f3_inv
        inner = f1 + f2 - f3_inv
        b_val = Fraction(random.choice([3, 5, 7, 9]), random.choice([4, 8, 10]))
        B_target = Fraction(random.choice([-3, -2, 2, 3]), random.choice([5, 7]))
        if f1 != f2 and f3.denominator > 1 and b_val.denominator > 1 and inner != 0 and B_target.denominator > 1:
            B_val = b_val * inner
            b_find = B_target / inner
            if B_val.denominator > 1 and b_find.denominator > 1:
                break

    noidungcauhoi = ('''Cho biểu thức $B = %s \\cdot b + %s \\cdot b - b : %s$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn biểu thức $B$ theo $b$, rồi tính giá trị của $B$ khi $b = %s$.
\\item Tìm phân số $b$ sao cho $B = %s$.
\\end{enumEX}''' % (
        fmt_num(f1), fmt_num(f2), fmt_num(f3), fmt_num(b_val), fmt_num(B_target)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi phép chia $b : %s = b \\cdot %s$ rồi đặt $b$ làm thừa số chung:\\\\
$B = b \\cdot \\left(%s + %s - %s\\right) = %s \\cdot b$.\\\\
Thay $b = %s$ vào biểu thức rút gọn, ta được: $B = %s \\cdot %s = %s$.
\\item Với $B = %s$, ta có $%s \\cdot b = %s \\Rightarrow b = %s : %s = %s$.
\\end{enumEX}''' % (
        fmt_num(f3), fmt_num(f3_inv), fmt_num(f1), fmt_num(f2), fmt_num(f3_inv), fmt_num(inner),
        fmt_num(b_val), fmt_num(inner), fmt_num(b_val), fmt_num(B_val),
        fmt_num(B_target), fmt_num(inner), fmt_num(B_target), fmt_num(B_target), fmt_num(inner), fmt_num(b_find)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

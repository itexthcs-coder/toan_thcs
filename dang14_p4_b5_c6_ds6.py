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

def bt_dang14_p4_b5_c6_ds6(self):
    # Dạng 14: Rút gọn tổng sai phân quy luật S rồi thực hiện cả hai bài toán phân số với S
    k = random.choice([8, 9, 10, 12, 15, 19])
    S_val = Fraction(k, k + 1)
    f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7, 9]))
    f2 = Fraction(random.choice([2, 3, 5]), random.choice([4, 6, 8]))
    while f1 == f2 or f1.denominator == 1 or f2.denominator == 1:
        f2 = Fraction(random.choice([2, 3, 5]), random.choice([4, 6, 8]))

    valA = S_val * f1
    valX = S_val / f2
    expr_sum = '\\dfrac{1}{1 \\cdot 2} + \\dfrac{1}{2 \\cdot 3} + \\dfrac{1}{3 \\cdot 4} + \\ldots + \\dfrac{1}{%s \\cdot %s}' % (k, k + 1)

    noidungcauhoi = ('''Cho tổng $S = %s$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn tổng $S$, rồi tính giá trị $%s$ của $S$.
\\item Tìm phân số $X$, biết $%s$ của $X$ bằng $S$.
\\end{enumEX}''' % (expr_sum, fmt_num(f1), fmt_num(f2)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Áp dụng công thức $\\dfrac{1}{n(n+1)} = \\dfrac{1}{n} - \\dfrac{1}{n+1}$:\\\\
$S = \\left(1 - \\dfrac{1}{2}\\right) + \\left(\\dfrac{1}{2} - \\dfrac{1}{3}\\right) + \\ldots + \\left(\\dfrac{1}{%s} - \\dfrac{1}{%s}\\right) = 1 - \\dfrac{1}{%s} = %s$.\\\\
Giá trị $%s$ của $S$ là: $%s \\cdot %s = %s$.
\\item Vì $%s$ của $X$ bằng $S = %s$ nên:\\\\
$X = %s : %s = %s \\cdot %s = %s$.
\\end{enumEX}''' % (
        k, k + 1, k + 1, fmt_num(S_val),
        fmt_num(f1), fmt_num(S_val), fmt_num(f1), fmt_num(valA),
        fmt_num(f2), fmt_num(S_val),
        fmt_num(S_val), fmt_num(f2), fmt_num(S_val), fmt_num(Fraction(1) / f2), fmt_num(valX)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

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

def bt_dang14_p4_b4_c6_ds6(self):
    # Dạng 14: Tìm hai phân số dương A và B khi biết thương A : B = r và tổng (hoặc hiệu) của chúng
    while True:
        B = Fraction(random.choice([3, 5, 7, 9]), random.choice([4, 5, 8, 10]))
        r = Fraction(random.choice([3, 4, 5, 7]), random.choice([2, 3, 5]))
        if B.denominator > 1 and r.denominator > 1 and r != 1:
            A = B * r
            mode = random.choice(['sum', 'diff'])
            if mode == 'sum':
                val = A + B
                break
            elif A > B:
                val = A - B
                break

    rel_txt = 'A + B = %s' % fmt_num(val) if mode == 'sum' else 'A - B = %s' % fmt_num(val)
    coef = (r + 1) if mode == 'sum' else (r - 1)
    sign_op = '+' if mode == 'sum' else '-'

    noidungcauhoi = ('''Tìm hai phân số dương $A$ và $B$, biết thương $A : B = %s$ và $%s$.
\\begin{enumEX}[a)]{1}
\\item Tìm phân số $B$ và phân số $A$.
\\item Kiểm chứng lại giá trị $A : B$ và tính tích $A \\cdot B$.
\\end{enumEX}''' % (fmt_num(r), rel_txt))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Từ $A : B = %s \\Rightarrow A = %s \\cdot B$. Thay vào $%s$ ta được:\\\\
$%s \\cdot B %s B = %s \\Rightarrow \\left(%s %s 1\\right) \\cdot B = %s \\Rightarrow %s \\cdot B = %s$.\\\\
Suy ra $B = %s : %s = %s$ và $A = %s \\cdot %s = %s$.
\\item Kiểm chứng: $A : B = %s : %s = %s$ (đúng với đề bài).\\\\
Tích của hai phân số là $A \\cdot B = %s \\cdot %s = %s$.
\\end{enumEX}''' % (
        fmt_num(r), fmt_num(r), rel_txt,
        fmt_num(r), sign_op, fmt_num(val), fmt_num(r), sign_op, fmt_num(val), fmt_num(coef), fmt_num(val),
        fmt_num(val), fmt_num(coef), fmt_num(B), fmt_num(r), fmt_num(B), fmt_num(A),
        fmt_num(A), fmt_num(B), fmt_num(A / B),
        fmt_num(A), fmt_num(B), fmt_num(A * B)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

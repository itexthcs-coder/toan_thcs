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

def bt_dang12_p4_b4_c6_ds6(self):
    # Dạng 12: Tính tích hai dãy phân số quy luật P, Q rồi tính P*Q và P:Q
    n = random.choice([8, 9, 10, 12, 15, 19])
    P = Fraction(1, n)
    Q = Fraction(n + 1, 2)
    prod = P * Q
    quot = P / Q

    exprP = '\\left(1 - \\dfrac{1}{2}\\right)\\left(1 - \\dfrac{1}{3}\\right)\\left(1 - \\dfrac{1}{4}\\right)\\cdots\\left(1 - \\dfrac{1}{%s}\\right)' % n
    exprQ = '\\left(1 + \\dfrac{1}{2}\\right)\\left(1 + \\dfrac{1}{3}\\right)\\left(1 + \\dfrac{1}{4}\\right)\\cdots\\left(1 + \\dfrac{1}{%s}\\right)' % n

    noidungcauhoi = ('''Cho hai biểu thức tích:
$P = %s$ và $Q = %s$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn từng ngoặc rồi tính giá trị của $P$ và $Q$.
\\item Tính giá trị của $P \\cdot Q$ và $P : Q$.
\\end{enumEX}''' % (exprP, exprQ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Thực hiện phép tính trong từng ngoặc và giản ước chéo tử với mẫu:\\\\
$P = \\dfrac{1}{2} \\cdot \\dfrac{2}{3} \\cdot \\dfrac{3}{4} \\cdot \\ldots \\cdot \\dfrac{%s}{%s} = \\dfrac{1}{%s}$.\\\\
$Q = \\dfrac{3}{2} \\cdot \\dfrac{4}{3} \\cdot \\dfrac{5}{4} \\cdot \\ldots \\cdot \\dfrac{%s}{%s} = %s$.
\\item Tính tích và thương:\\\\
$P \\cdot Q = %s \\cdot %s = %s$;\\\\
$P : Q = %s : %s = %s \\cdot %s = %s$.
\\end{enumEX}''' % (
        n - 1, n, n,
        n + 1, n, fmt_num(Q),
        fmt_num(P), fmt_num(Q), fmt_num(prod),
        fmt_num(P), fmt_num(Q), fmt_num(P), fmt_num(Fraction(1) / Q), fmt_num(quot)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

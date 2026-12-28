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

def bt_dang10_p4_b4_c6_ds6(self):
    # Dạng 10: Hoàn thiện sơ đồ hai nhánh nhân chia phân số (TikZ) rồi tính tích và thương kết quả
    while True:
        f0 = Fraction(random.choice([3, 4, 5, 7]), random.choice([4, 5, 6]))
        f1 = Fraction(random.choice([-3, -2, 2, 3]), random.choice([5, 7]))
        f2 = Fraction(random.choice([2, 3, 4]), random.choice([3, 5]))
        f3 = Fraction(random.choice([2, 3, 5]), random.choice([4, 7]))
        f4 = Fraction(random.choice([-4, -3, 3, 4]), random.choice([5, 9]))
        if f0.denominator > 1 and f1.denominator > 1 and f2.denominator > 1 and f3.denominator > 1 and f4.denominator > 1:
            m1 = f0 * f1
            x_top = m1 / f2
            m2 = f0 / f3
            x_bot = m2 * f4
            if x_top != x_bot and x_top.denominator > 1 and x_bot.denominator > 1:
                break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.2) rectangle (1.8,2.2);\n'
        '\\node at (0.9,1.7) {$%s$};\n'
        '\\draw[line width=1pt, ->] (1.8,1.9) -- (3.8,2.7) node[midway, above left] {$\\cdot %s$};\n'
        '\\draw[line width=1pt, ->] (1.8,1.5) -- (3.8,0.7) node[midway, below left] {$: %s$};\n'
        '\\draw[line width=1pt] (3.8,2.2) rectangle (5.6,3.2);\n'
        '\\node at (4.7,2.7) {$M$};\n'
        '\\draw[line width=1pt] (3.8,0.2) rectangle (5.6,1.2);\n'
        '\\node at (4.7,0.7) {$N$};\n'
        '\\draw[line width=1pt, ->] (5.6,2.7) -- (7.6,2.7) node[midway, above] {$: %s$};\n'
        '\\draw[line width=1pt, ->] (5.6,0.7) -- (7.6,0.7) node[midway, above] {$\\cdot %s$};\n'
        '\\draw[line width=1pt] (7.6,2.2) rectangle (9.4,3.2);\n'
        '\\node at (8.5,2.7) {$X$};\n'
        '\\draw[line width=1pt] (7.6,0.2) rectangle (9.4,1.2);\n'
        '\\node at (8.5,0.7) {$Y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (fmt_num(f0), fmt_num(f1), fmt_num(f3), fmt_num(f2), fmt_num(f4))

    noidungcauhoi = ('''Quan sát sơ đồ phép tính hai nhánh dưới đây:
%s
\\begin{enumEX}[a)]{1}
\\item Tìm các phân số tối giản điền vào các ô $M, X$ (nhánh trên) và $N, Y$ (nhánh dưới).
\\item Tính tích $X \\cdot Y$ và thương $X : Y$.
\\end{enumEX}''' % tikz)

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nhánh trên: $M = %s \\cdot %s = %s$; $X = %s : %s = %s \\cdot %s = %s$.\\\\
Nhánh dưới: $N = %s : %s = %s \\cdot %s = %s$; $Y = %s \\cdot %s = %s$.
\\item Tích và thương hai kết quả cuối là:\\\\
$X \\cdot Y = %s \\cdot %s = %s$;\\\\
$X : Y = %s : %s = %s \\cdot %s = %s$.
\\end{enumEX}''' % (
        fmt_num(f0), fmt_num(f1), fmt_num(m1), fmt_num(m1), fmt_num(f2), fmt_num(m1), fmt_num(Fraction(1) / f2), fmt_num(x_top),
        fmt_num(f0), fmt_num(f3), fmt_num(f0), fmt_num(Fraction(1) / f3), fmt_num(m2), fmt_num(m2), fmt_num(f4), fmt_num(x_bot),
        fmt_num(x_top), fmt_num(x_bot), fmt_num(x_top * x_bot),
        fmt_num(x_top), fmt_num(x_bot), fmt_num(x_top), fmt_num(Fraction(1) / x_bot), fmt_num(x_top / x_bot)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

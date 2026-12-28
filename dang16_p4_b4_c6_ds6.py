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

def bt_dang16_p4_b4_c6_ds6(self):
    # Dạng 16 (Ứng dụng): Hình chữ nhật ghép tam giác vuông có kích thước và diện tích phân số (TikZ)
    while True:
        ab = Fraction(random.choice([7, 9, 11]), random.choice([2, 3, 4]))
        bc = Fraction(random.choice([5, 7, 9]), random.choice([3, 4, 5]))
        ce = Fraction(random.choice([3, 4, 5]), random.choice([2, 3, 4]))
        if ab.denominator > 1 and bc.denominator > 1 and ce.denominator > 1 and ab > bc:
            S_rect = ab * bc
            S_tri = Fraction(1, 2) * bc * ce
            S_tot = S_rect + S_tri
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (4.2,0) -- (6.0,0) -- (4.2,2.4) -- (0,2.4) -- cycle;\n'
        '\\draw[line width=1pt, dashed] (4.2,0) -- (4.2,2.4);\n'
        '\\fill (0,2.4) circle (1pt) node[above left] {$A$};\n'
        '\\fill (0,0) circle (1pt) node[below left] {$D$};\n'
        '\\fill (4.2,0) circle (1pt) node[below] {$C$};\n'
        '\\fill (4.2,2.4) circle (1pt) node[above] {$B$};\n'
        '\\fill (6.0,0) circle (1pt) node[below right] {$E$};\n'
        '\\node[above] at (2.1,2.4) {$%s\\text{ m}$};\n'
        '\\node[below] at (5.1,0) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (fmt_num(ab), fmt_num(ce))

    noidungcauhoi = ('''Một mảnh đất $ABED$ gồm hình chữ nhật $ABCD$ ghép với tam giác vuông $BCE$ tại $C$ (như hình vẽ). Biết diện tích hình chữ nhật $ABCD$ là $%s\\text{ m}^2$, chiều dài $AB = %s\\text{ m}$ và đoạn $CE = %s\\text{ m}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính chiều rộng $BC$ và chu vi hình chữ nhật $ABCD$.
\\item Tính diện tích tam giác $BCE$ và tổng diện tích của cả mảnh đất $ABED$.
\\end{enumEX}''' % (
        fmt_num(S_rect), fmt_num(ab), fmt_num(ce), tikz
    ))

    peri = 2 * (ab + bc)
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chiều rộng $BC$ của hình chữ nhật $ABCD$ là:\\\\
$BC = %s : %s = %s \\cdot %s = %s$ ($\\text{m}$).\\\\
Chu vi hình chữ nhật $ABCD$ là:\\\\
$2 \\cdot \\left(%s + %s\\right) = %s$ ($\\text{m}$).
\\item Diện tích tam giác vuông $BCE$ là:\\\\
$S_{\\Delta BCE} = \\dfrac{1}{2} \\cdot BC \\cdot CE = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s$ ($\\text{m}^2$).\\\\
Tổng diện tích của mảnh đất $ABED$ là:\\\\
$S_{ABED} = %s + %s = %s$ ($\\text{m}^2$).
\\end{enumEX}''' % (
        fmt_num(S_rect), fmt_num(ab), fmt_num(S_rect), fmt_num(Fraction(1) / ab), fmt_num(bc),
        fmt_num(ab), fmt_num(bc), fmt_num(peri),
        fmt_num(bc), fmt_num(ce), fmt_num(S_tri),
        fmt_num(S_rect), fmt_num(S_tri), fmt_num(S_tot)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

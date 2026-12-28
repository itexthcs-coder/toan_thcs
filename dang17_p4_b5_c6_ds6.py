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

def bt_dang17_p4_b5_c6_ds6(self):
    # Dạng 17 (Ứng dụng): Leo núi qua 3 chặng 5 phút và phần còn lại (mở rộng LT chung VD2, TikZ)
    while True:
        p = random.choice([5, 6, 8])
        q = random.choice([i for i in [6, 7, 9, 10] if i != p])
        r = random.choice([i for i in [8, 9, 10, 12] if i != p and i != q])
        f_went = Fraction(1, p) + Fraction(1, q) + Fraction(1, r)
        if f_went < Fraction(4, 5):
            f_rem = 1 - f_went
            total_m = f_rem.denominator * random.choice([3, 4, 5])
            if 200 <= total_m <= 2500:
                rem_m = int(total_m * f_rem)
                first_m = Fraction(total_m, p)
                break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (8.8,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below=3pt] {Chân núi};\n'
        '\\fill (2.0,0) circle (1.5pt);\n'
        '\\fill (3.8,0) circle (1.5pt);\n'
        '\\fill (5.4,0) circle (1.5pt);\n'
        '\\fill (8.8,0) circle (1.5pt) node[below=3pt] {Đỉnh núi};\n'
        '\\node[above=3pt] at (1.0,0) {$\\dfrac{1}{%s}$};\n'
        '\\node[above=3pt] at (2.9,0) {$\\dfrac{1}{%s}$};\n'
        '\\node[above=3pt] at (4.6,0) {$\\dfrac{1}{%s}$};\n'
        '\\node[above=3pt] at (7.1,0) {Còn lại: $%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (p, q, r, rem_m)

    noidungcauhoi = ('''Trong một buổi leo núi, trong $5$ phút đầu bạn Nam đi được $\\dfrac{1}{%s}$ quãng đường; $5$ phút tiếp theo đi được $\\dfrac{1}{%s}$ quãng đường; $5$ phút sau nữa đi được $\\dfrac{1}{%s}$ quãng đường (như sơ đồ). Phần đường còn lại để lên tới đỉnh núi dài $%s\\text{ m}$.
%s
\\begin{enumEX}[a)]{1}
\\item Hỏi sau $15$ phút bạn Nam đã đi được bao nhiêu phần quãng đường và còn lại bao nhiêu phần quãng đường?
\\item Tính tổng chiều dài quãng đường leo núi và độ dài quãng đường bạn Nam đi được trong $5$ phút đầu tiên.
\\end{enumEX}''' % (p, q, r, rem_m, tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Sau $15$ phút, bạn Nam đã đi được số phần quãng đường là:\\\\
$\\dfrac{1}{%s} + \\dfrac{1}{%s} + \\dfrac{1}{%s} = %s$ (quãng đường).\\\\
Phần quãng đường còn lại chiếm: $1 - %s = %s$ (quãng đường).
\\item Tổng chiều dài quãng đường leo núi là: $%s : %s = %s$ ($\\text{m}$).\\\\
Quãng đường bạn Nam đi được trong $5$ phút đầu là: $%s \\cdot \\dfrac{1}{%s} = %s$ ($\\text{m}$).
\\end{enumEX}''' % (
        p, q, r, fmt_num(f_went),
        fmt_num(f_went), fmt_num(f_rem),
        rem_m, fmt_num(f_rem), total_m,
        total_m, p, fmt_num(first_m)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

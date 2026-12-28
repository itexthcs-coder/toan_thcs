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

def bt_dang17_p4_b4_c6_ds6(self):
    # Dạng 17 (Ứng dụng): Chuyển động hai chặng AC và CB, tính độ dài và vận tốc trung bình phân số (TikZ)
    while True:
        v1 = random.choice([12, 15, 18, 24])
        m1 = random.choice([20, 25, 40, 45])
        t1 = Fraction(m1, 60)
        s1 = v1 * t1
        s2 = Fraction(random.choice([9, 11, 13, 15]), random.choice([2, 4]))
        m2 = random.choice([15, 20, 30, 45])
        t2 = Fraction(m2, 60)
        v2 = s2 / t2
        t_tot = t1 + t2
        s_tot = s1 + s2
        v_avg = s_tot / t_tot
        if t1.denominator > 1 and s2.denominator > 1 and v1 != v2 and v_avg.denominator > 1:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (8.8,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below=3pt] {$A$};\n'
        '\\fill (4.4,0) circle (1.5pt) node[below=3pt] {$C$};\n'
        '\\fill (8.8,0) circle (1.5pt) node[below=3pt] {$B$};\n'
        '\\node[above=3pt] at (2.2,0) {$%s\\text{ km/h},\\;%s\\text{ phút}$};\n'
        '\\node[above=3pt] at (6.6,0) {$%s\\text{ km},\\;%s\\text{ phút}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v1, m1, fmt_num(s2), m2)

    noidungcauhoi = ('''Một người đi xe đạp từ $A$ đến $B$ gồm hai chặng đường (như hình vẽ): trên chặng $AC$, người đó đi với vận tốc $%s\\text{ km/h}$ trong $%s$ phút; trên chặng $CB$ dài $%s\\text{ km}$, người đó đi hết $%s$ phút.
%s
\\begin{enumEX}[a)]{1}
\\item Tính độ dài quãng đường $AC$ và vận tốc của người đó trên chặng $CB$.
\\item Tính tổng thời gian đi và vận tốc trung bình của người đó trên cả quãng đường $AB$ (viết dưới dạng phân số tối giản).
\\end{enumEX}''' % (
        v1, m1, fmt_num(s2), m2, tikz
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi thời gian chặng $AC$: $%s$ phút $= \\dfrac{%s}{60} = %s$ giờ.\\\\
Độ dài quãng đường $AC$ là: $s_{AC} = %s \\cdot %s = %s$ ($\\text{km}$).\\\\
Đổi thời gian chặng $CB$: $%s$ phút $= \\dfrac{%s}{60} = %s$ giờ.\\\\
Vận tốc trên chặng $CB$ là: $v_{CB} = %s : %s = %s$ ($\\text{km/h}$).
\\item Tổng độ dài quãng đường $AB$ là $%s + %s = %s$ ($\\text{km}$).\\\\
Tổng thời gian đi từ $A$ đến $B$ là $%s + %s = %s$ (giờ).\\\\
Vận tốc trung bình trên cả quãng đường $AB$ là: $v_{\\text{tb}} = %s : %s = %s$ ($\\text{km/h}$).
\\end{enumEX}''' % (
        m1, m1, fmt_num(t1), v1, fmt_num(t1), fmt_num(s1),
        m2, m2, fmt_num(t2), fmt_num(s2), fmt_num(t2), fmt_num(v2),
        fmt_num(s1), fmt_num(s2), fmt_num(s_tot),
        fmt_num(t1), fmt_num(t2), fmt_num(t_tot),
        fmt_num(s_tot), fmt_num(t_tot), fmt_num(v_avg)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

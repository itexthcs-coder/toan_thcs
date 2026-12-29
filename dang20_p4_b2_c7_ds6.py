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

def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang20_p4_b2_c7_ds6(self):
    # Dạng 20 (Thực tế - Hình học): Khu đất hình thang vuông gồm hình chữ nhật và tam giác vuông kích thước thập phân (TikZ cố định tọa độ)
    h = Fraction(random.choice([65, 75, 85]), 10)   # chiều rộng hình chữ nhật
    a = Fraction(random.choice([104, 124]), 10)     # đáy nhỏ (chiều dài HCN)
    t = Fraction(random.choice([32, 44]), 10)       # đáy tam giác vuông
    b = a + t                                       # đáy lớn
    s_rect = a * h
    s_tri = (t * h) / 2
    s_tot = s_rect + s_tri
    # Calculate tile/seed usage rate per m2:
    kg_rate = Fraction(random.choice([2, 4]), 10)   # 0,2 hoặc 0,4 kg phân bón/m2
    tot_kg = s_tot * kg_rate

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.6);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (H) at (4.4,0);\n'
        '\\coordinate (B) at (4.4,2.6);\n'
        '\\coordinate (C) at (6.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(H);\n'
        '\\node[left=3pt] at (0,1.3) {$%s\\text{ m}$};\n'
        '\\node[above=2pt] at (2.2,2.6) {$%s\\text{ m}$};\n'
        '\\node[below=2pt] at (2.2,0) {$%s\\text{ m}$};\n'
        '\\node[below=2pt] at (5.4,0) {$%s\\text{ m}$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_dec(h), _fmt_dec(a), _fmt_dec(a), _fmt_dec(t))

    noidungcauhoi = ('''Một thửa ruộng hình thang vuông $ABCD$ được chia thành phần hình chữ nhật $ABHD$ và tam giác vuông $BHC$ có kích thước như hình vẽ:\n%s
\\begin{enumEX}[a)]{1}
\\item Tính diện tích phần hình chữ nhật $ABHD$, diện tích phần tam giác vuông $BHC$ và tổng diện tích cả thửa ruộng $ABCD$.
\\item Biết trung bình mỗi mét vuông ruộng cần bón $%s\\text{ kg}$ phân hữu cơ. Tính tổng khối lượng phân hữu cơ cần dùng cho cả thửa ruộng trên.
\\end{enumEX}''' % (tikz, _fmt_dec(kg_rate)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Diện tích hình chữ nhật $ABHD$ là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Diện tích tam giác vuông $BHC$ là: $(%s \\cdot %s) : 2 = %s\\text{ (m}^2\\text{)}$.\\\\
Tổng diện tích cả thửa ruộng $ABCD$ là: $%s + %s = %s\\text{ (m}^2\\text{)}$.
\\item Tổng khối lượng phân hữu cơ cần dùng cho cả thửa ruộng là: $%s \\cdot %s = %s\\text{ (kg)}$.
\\end{enumEX}''' % (
        _fmt_dec(a), _fmt_dec(h), _fmt_dec(s_rect),
        _fmt_dec(t), _fmt_dec(h), _fmt_dec(s_tri),
        _fmt_dec(s_rect), _fmt_dec(s_tri), _fmt_dec(s_tot),
        _fmt_dec(s_tot), _fmt_dec(kg_rate), _fmt_dec(tot_kg)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

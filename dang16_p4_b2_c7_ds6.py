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

def bt_dang16_p4_b2_c7_ds6(self):
    # Dạng 16 (Thực tế): Tàu thăm dò đáy biển lặn xuống và nổi lên (mở rộng bài mở đầu & VD4 trang 34, TikZ cố định tọa độ)
    h0 = -Fraction(random.choice([21, 32, 35]), 100)
    rate = Fraction(random.choice([18, 21, 25]), 1000)
    t = random.choice([8, 10])
    h1 = h0 - rate * t
    up_d = Fraction(random.choice([11, 14, 16]), 100)
    h2 = h1 + up_d
    total_move = rate * t + up_d

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.2);\n'
        '\\draw[line width=1pt, dashed] (0,2.5) -- (4.4,2.5);\n'
        '\\draw[line width=1pt] (-0.15,2.5) -- (0.15,2.5);\n'
        '\\node[left=4pt] at (-0.15,2.5) {$0\\text{ km}$};\n'
        '\\fill (1.8,1.8) circle (1.5pt) node[right=4pt] {Ban đầu: $%s\\text{ km}$};\n'
        '\\fill (1.8,1.1) circle (1.5pt) node[right=4pt] {Vị trí $B$ (sau khi nổi)};\n'
        '\\fill (1.8,0.4) circle (1.5pt) node[right=4pt] {Vị trí $A$ (sau %s phút lặn)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_dec(h0), t)

    noidungcauhoi = ('''Một tàu thăm dò đáy biển đang ở độ cao $%s\\text{ km}$ so với mực nước biển. Tàu lặn sâu xuống thêm với tốc độ $%s\\text{ km/phút}$ trong $%s$ phút tới vị trí $A$, rồi nổi lên thêm $%s\\text{ km}$ tới vị trí $B$.\n%s
\\begin{enumEX}[a)]{1}
\\item Tính độ cao của tàu so với mực nước biển tại vị trí $A$ và vị trí $B$.
\\item Tính tổng quãng đường theo phương thẳng đứng tàu đã di chuyển qua hai giai đoạn đó.
\\end{enumEX}''' % (_fmt_dec(h0), _fmt_dec(rate), t, _fmt_dec(up_d), tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Sau $%s$ phút, tàu lặn thêm được: $%s \\cdot %s = %s\\text{ (km)}$.\\\\
Độ cao tại vị trí $A$: $%s - %s = %s\\text{ (km)}$.\\\\
Độ cao tại vị trí $B$: $%s + %s = %s\\text{ (km)}$.
\\item Tổng quãng đường tàu di chuyển theo phương thẳng đứng là: $%s + %s = %s\\text{ (km)}$.
\\end{enumEX}''' % (
        t, _fmt_dec(rate), t, _fmt_dec(rate * t),
        _fmt_dec(h0), _fmt_dec(rate * t), _fmt_dec(h1),
        _fmt_dec(h1), _fmt_dec(up_d), _fmt_dec(h2),
        _fmt_dec(rate * t), _fmt_dec(up_d), _fmt_dec(total_move)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

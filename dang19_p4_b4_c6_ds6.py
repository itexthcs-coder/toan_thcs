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

def bt_dang19_p4_b4_c6_ds6(self):
    # Dạng 19 (Ứng dụng): Bài toán hai vòi chảy vào và một vòi xả nước (TikZ)
    while True:
        t1 = random.choice([3, 4, 5, 6])
        t2 = random.choice([i for i in [4, 5, 6, 8] if i != t1])
        t3 = random.choice([8, 10, 12, 15])
        net = Fraction(1, t1) + Fraction(1, t2) - Fraction(1, t3)
        if net > Fraction(1, 10):
            f0 = Fraction(random.choice([1, 2]), random.choice([3, 4, 5]))
            rem = Fraction(1) - f0
            time_fill = rem / net
            if time_fill.denominator <= 24:
                break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.5,2.5);\n'
        '\\draw[line width=1pt, ->] (-0.8,2.2) -- (0.3,2.2);\n'
        '\\node[left] at (-0.8,2.2) {Vòi 1 ($%s$ giờ)};\n'
        '\\draw[line width=1pt, ->] (5.3,2.2) -- (4.2,2.2);\n'
        '\\node[right] at (5.3,2.2) {Vòi 2 ($%s$ giờ)};\n'
        '\\draw[line width=1pt, ->] (4.5,0.4) -- (5.5,0.4);\n'
        '\\node[right] at (5.5,0.4) {Vòi xả ($%s$ giờ)};\n'
        '\\draw[line width=1pt, dashed] (0,0.8) -- (4.5,0.8);\n'
        '\\node at (2.25,0.4) {Có sẵn $%s$ bể};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (t1, t2, t3, fmt_num(f0))

    noidungcauhoi = ('''Một bể nước có hai vòi cấp nước và một vòi xả đáy (như hình vẽ). Nếu chảy một mình thì vòi 1 chảy đầy bể trong $%s$ giờ, vòi 2 chảy đầy bể trong $%s$ giờ, còn vòi xả tháo cạn toàn bộ bể đầy nước trong $%s$ giờ.
%s
\\begin{enumEX}[a)]{1}
\\item Trong $1$ giờ, nếu mở cả ba vòi cùng lúc thì lượng nước tăng thêm chiếm bao nhiêu phần bể?
\\item Nếu bể đang có sẵn $%s$ dung tích bể và mở đồng thời cả ba vòi thì sau bao nhiêu giờ sẽ đầy bể?
\\end{enumEX}''' % (t1, t2, t3, tikz, fmt_num(f0)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Trong $1$ giờ:\\\\
Vòi 1 chảy được $\\dfrac{1}{%s}$ bể; vòi 2 chảy được $\\dfrac{1}{%s}$ bể; vòi xả tháo ra $\\dfrac{1}{%s}$ bể.\\\\
Khi mở cả ba vòi cùng lúc, trong $1$ giờ bể nhận thêm:\\\\
$\\dfrac{1}{%s} + \\dfrac{1}{%s} - \\dfrac{1}{%s} = %s$ (bể).
\\item Phần bể còn trống cần bơm thêm là $1 - %s = %s$ (bể).\\\\
Thời gian để đầy bể khi mở cả ba vòi là:\\\\
$%s : %s = %s \\cdot %s = %s$ (giờ).
\\end{enumEX}''' % (
        t1, t2, t3,
        t1, t2, t3, fmt_num(net),
        fmt_num(f0), fmt_num(rem),
        fmt_num(rem), fmt_num(net), fmt_num(rem), fmt_num(Fraction(1) / net), fmt_num(time_fill)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

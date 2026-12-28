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

def bt_dang19_p4_b5_c6_ds6(self):
    # Dạng 19 (Ứng dụng): Đi xe đạp vs đi bộ đến trường và tính giờ xuất phát hợp lý (6.43, TikZ)
    while True:
        v1 = random.choice([12, 15, 16, 18])
        t1 = Fraction(random.choice([1, 2]), random.choice([4, 5, 6]))
        S = v1 * t1
        v2 = random.choice([4, 5, 6])
        t2 = S / v2
        if t1.denominator > 1 and t2.denominator > 1 and 60 % t2.denominator == 0:
            mins2 = int(t2 * 60)
            if 20 <= mins2 <= 55:
                break

    depart_min = 60 - mins2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (7.2,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below=3pt] {Nhà};\n'
        '\\fill (7.2,0) circle (1.5pt) node[below=3pt] {Trường};\n'
        '\\node[above=4pt] at (3.6,0) {Đi xe đạp: $%s\\text{ km/h}$, hết $%s$ giờ};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v1, fmt_num(t1))

    noidungcauhoi = ('''Hằng ngày bạn Hà đi xe đạp từ nhà đến trường với vận tốc $%s\\text{ km/h}$ hết $%s$ giờ. Hôm nay xe đạp bị hỏng nên Hà phải đi bộ đến trường với vận tốc $%s\\text{ km/h}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính độ dài quãng đường từ nhà đến trường và thời gian Hà đi bộ hôm nay (ra đơn vị giờ và phút).
\\item Biết buổi học bắt đầu lúc $7$ giờ $00$ phút; hỏi hôm nay Hà phải xuất phát chậm nhất lúc mấy giờ mấy phút để đến trường đúng giờ?
\\end{enumEX}''' % (v1, fmt_num(t1), v2, tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Độ dài quãng đường từ nhà đến trường là: $%s \\cdot %s = %s\\text{ (km)}$.\\\\
Thời gian bạn Hà đi bộ đến trường là: $%s : %s = %s$ (giờ) $= %s \\cdot 60 = %s$ phút.
\\item Để có mặt tại trường chậm nhất lúc $7$ giờ $00$ phút ($6$ giờ $60$ phút), Hà phải xuất phát lúc $6$ giờ $%s$ phút ($60 - %s = %s$).
\\end{enumEX}''' % (
        v1, fmt_num(t1), fmt_num(S),
        fmt_num(S), v2, fmt_num(t2), fmt_num(t2), mins2,
        depart_min, mins2, depart_min
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

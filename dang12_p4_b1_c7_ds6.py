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

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang12_p4_b1_c7_ds6(self):
    # Dạng 12: Đọc và xác định số đối của các điểm trên trục số thập phân (TikZ cố định tọa độ)
    # Fixed axis from -2 to 1 with 5 sub-intervals per unit (step = 0,2 or 0,4 -> let's use labels -2,-1,0,1 or -4,-2,0,2!)
    u = random.choice([1, 2]) # u=1 -> step=0,2; u=2 -> step=0,4
    step10 = 2 * u            # tenths: 2 or 4 (0,2 or 0,4)
    # Fixed coordinates on axis x in [0..9] (15 intervals of 0.6cm; origin 0 at x=6.0, i=10):
    # A at i=2 (-8 steps from 0 -> x=1.2)
    # B at i=6 (-4 steps from 0 -> x=3.6)
    # C at i=13 (+3 steps from 0 -> x=7.8)
    vA = -8 * step10
    vB = -4 * step10
    vC = 3 * step10
    sA, sB, sC = _fmt_dec_int_p10(vA, 1), _fmt_dec_int_p10(vB, 1), _fmt_dec_int_p10(vC, 1)
    s_step = _fmt_dec_int_p10(step10, 1)

    subticks = '\n'.join(
        '\\draw[line width=1pt] (%s,-0.07) -- (%s,0.07);' % (round(i * 0.6, 2), round(i * 0.6, 2))
        for i in range(16)
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-0.4,0) -- (9.8,0);\n'
        '%s\n'
        '\\draw[line width=1pt] (0,-0.16) -- (0,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (3,-0.16) -- (3,0.16) node[below=10pt] {$%s$};\n'
        '\\draw[line width=1pt] (6,-0.16) -- (6,0.16) node[below=10pt] {$0$};\n'
        '\\draw[line width=1pt] (9,-0.16) -- (9,0.16) node[below=10pt] {$%s$};\n'
        '\\fill (1.2,0) circle (1.5pt) node[above=5pt] {$A$};\n'
        '\\fill (3.6,0) circle (1.5pt) node[above=5pt] {$B$};\n'
        '\\fill (7.8,0) circle (1.5pt) node[above=5pt] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (subticks, -2 * u, -1 * u, 1 * u)

    oppA, oppB, oppC = sA[1:], sB[1:], '-' + sC
    all_six = sorted([Fraction(vA, 10), Fraction(vB, 10), Fraction(vC, 10), Fraction(-vA, 10), Fraction(-vB, 10), Fraction(-vC, 10)])
    all_six_str = ';\\;'.join(_fmt_dec_int_p10(int(v * 10), 1) for v in all_six)

    noidungcauhoi = ('''Quan sát trục số dưới đây (các khoảng chia nhỏ đều bằng nhau):\n%s
\\begin{enumEX}[a)]{1}
\\item Xác định giá trị của mỗi khoảng chia nhỏ và viết các số thập phân biểu diễn bởi ba điểm $A, B, C$.
\\item Tìm số đối của các số ứng với $A, B, C$, rồi sắp xếp cả sáu số đó theo thứ tự từ bé đến lớn.
\\end{enumEX}''' % tikz)

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Từ $0$ đến $%s$ được chia thành $5$ khoảng nhỏ bằng nhau, nên mỗi khoảng chia nhỏ ứng với $%s$ đơn vị.\\\\
Điểm $A$ nằm bên trái $0$ đúng $8$ khoảng nhỏ nên biểu diễn số $%s$; điểm $B$ nằm bên trái $0$ đúng $4$ khoảng nhỏ nên biểu diễn số $%s$; điểm $C$ nằm bên phải $0$ đúng $3$ khoảng nhỏ nên biểu diễn số $%s$.
\\item Số đối của $%s$; $%s$; $%s$ lần lượt là $%s$; $%s$; $%s$.\\\\
Sắp xếp cả sáu số theo thứ tự từ bé đến lớn: $%s$.
\\end{enumEX}''' % (
        1 * u, s_step, sA, sB, sC,
        sA, sB, sC, oppA, oppB, oppC,
        all_six_str
    ))
    return _p4_wrap(noidungcauhoi, loigiai)

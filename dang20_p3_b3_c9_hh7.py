# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang20_p3_b3_c9_hh7(self):
    P = random.choice([24, 30, 36, 42])
    half_P = P // 2
    cnt = half_P - 1
    kq_str = str(cnt)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.0,0.2);\n'
        '\\coordinate (C) at (3.4,2.6);\n'
        '\\coordinate (D) at (0.5,2.3);\n'
        '\\coordinate (O) at (1.85,1.25);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (O) circle (1pt) node[above] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một sân khấu hình tứ giác $ABCD$ có chu vi bằng $%s\\text{ m}$, người ta căng hai dải ruy-băng theo hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Nếu tổng chiều dài hai dải ruy-băng $AC + BD$ (tính theo mét) là một số nguyên thì có bao nhiêu giá trị nguyên có thể có của tổng chiều dài hai dải ruy-băng đó? %s'
                     % (P, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Theo bất đẳng thức tam giác, tổng hai đường chéo của tứ giác thỏa mãn $\\dfrac{P}{2} < AC + BD < P$, tức là $%s < AC + BD < %s$.\\\\\n'
               'Vì $AC + BD$ là số nguyên nên tập các giá trị là $\\{%s; \\dots; %s\\}$, gồm $%s - %s = %s$ giá trị.'
               % (half_P, P, half_P + 1, P - 1, P - 1, half_P, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

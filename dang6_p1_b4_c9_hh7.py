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

def bt_dang6_p1_b4_c9_hh7(self):
    h_val = random.choice([Decimal('2.4'), Decimal('3.5'), Decimal('4.2'), Decimal('5')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (A) at (1.5,2.7);\n'
        '\\coordinate (I) at (1.76,0.95);\n'
        '\\coordinate (H) at (1.76,0);\n'
        '\\coordinate (K) at (2.43,1.88);\n'
        '\\coordinate (L) at (0.87,1.56);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(I) (B)--(I) (C)--(I) (I)--(H) (I)--(K) (I)--(L);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above left] {$I$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[above right] {$K$};\n'
        '\\fill (L) circle (1pt) node[above left] {$L$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có ba đường phân giác đồng quy tại $I$. Kẻ $IH \\perp BC$ ($H \\in BC$), $IK \\perp AC$ ($K \\in AC$) và $IL \\perp AB$ ($L \\in AB$). Biết $IH = %s\\text{ cm}$, độ dài đoạn thẳng $IK$ bằng bao nhiêu? %s'
                     % (fmt_num(h_val), tikz))
    da = '$%s\\text{ cm}$' % fmt_num(h_val)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(h_val * 2),
        '$%s\\text{ cm}$' % fmt_num(h_val / Decimal(2)),
        '$%s\\text{ cm}$' % fmt_num(h_val + Decimal('1.5'))
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $I$ là giao điểm ba đường phân giác của $\\Delta ABC$ nên $I$ cách đều ba cạnh của tam giác, suy ra $IH = IK = IL$. Do đó $IK = IH = %s\\text{ cm}$.' % fmt_num(h_val))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

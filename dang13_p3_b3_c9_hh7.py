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

def bt_dang13_p3_b3_c9_hh7(self):
    ab, bc, cd, da = random.choice([
        (3, 8, 5, 7),    # 5<x<11 and 2<x<12 -> 5<x<11 => max=10
        (4, 9, 3, 7),    # 5<x<13 and 4<x<10 -> 5<x<10 => max=9
        (2, 7, 4, 9),    # 5<x<9 and 5<x<13 -> 5<x<9 => max=8
        (5, 11, 4, 8),   # 6<x<16 and 4<x<12 -> 6<x<12 => max=11
    ])
    l1, r1 = abs(bc - ab), ab + bc
    l2, r2 = abs(da - cd), cd + da
    l_int, r_int = max(l1, l2), min(r1, r2)
    ans = r_int - 1
    kq_str = str(ans)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (1.5,2.2);\n'
        '\\coordinate (D) at (2.8,-2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho tứ giác $ABCD$ gồm hai tam giác $\\Delta ABC$ và $\\Delta ADC$ có chung cạnh $AC$ (như hình vẽ), biết $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $DA = %s\\text{ cm}$. Nếu độ dài $AC$ (tính theo $\\text{cm}$) là một số nguyên thì giá trị lớn nhất có thể của $AC$ bằng bao nhiêu? %s'
                     % (ab, bc, cd, da, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta ABC$: $%s < AC < %s$. Trong $\\Delta ADC$: $%s < AC < %s$.\\\\\n'
               'Kết hợp cả hai điều kiện, ta có $%s < AC < %s$.\\\\\n'
               'Vì $AC \\in \\mathbb{Z}$ nên giá trị lớn nhất của $AC$ là $%s\\text{ cm}$.'
               % (l1, r1, l2, r2, l_int, r_int, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

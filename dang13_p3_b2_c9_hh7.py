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

def bt_dang13_p3_b2_c9_hh7(self):
    # Dạng 13: Hình thang vuông ABCD, BH vuông góc CD, tính cạnh bên BC từ chu vi tam giác BHC (bộ 3-4-5)
    # Scaled 3-4-5 triples (BH, HC, BC): (1.8, 2.4, 3.0), (2.4, 3.2, 4.0), (3.6, 4.8, 6.0)
    bh, hc, bc = random.choice([
        (Decimal('1.8'), Decimal('2.4'), Decimal('3.0')),
        (Decimal('2.4'), Decimal('3.2'), Decimal('4.0')),
        (Decimal('3.6'), Decimal('4.8'), Decimal('6.0')),
    ])
    ab = random.choice([Decimal('2.5'), Decimal('3.2'), Decimal('3.8')])
    cd = ab + hc
    p_bhc = bh + hc + bc
    kq_str = fmt_num(bc)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (H) at (2.5,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (B) at (2.5,2.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(H);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25) (2.5,0.25)--(2.75,0.25)--(2.75,0);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^{\\circ}$) có $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và khoảng cách từ $B$ đến đường thẳng $CD$ bằng $%s\\text{ cm}$. Kẻ $BH \\perp CD$ tại $H$ (biết $DH = AB$ và $H$ nằm giữa $D, C$). Cho biết chu vi tam giác $BHC$ bằng $%s\\text{ cm}$, tính độ dài cạnh bên $BC$ (theo đơn vị $\\text{cm}$). %s'
                     % (fmt_num(ab), fmt_num(cd), fmt_num(bh), fmt_num(p_bhc), tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì khoảng cách từ $B$ đến đường thẳng $CD$ bằng $%s\\text{ cm}$ và $BH \\perp CD$ nên $BH = %s\\text{ cm}$.\\\\\n'
               'Vì $H$ nằm giữa $D$ và $C$ và $DH = AB = %s\\text{ cm}$ nên $HC = CD - DH = %s - %s = %s\\text{ cm}$.\\\\\n'
               'Từ chu vi tam giác $BHC$ bằng $%s\\text{ cm}$, ta có $BC = %s - (%s + %s) = %s\\text{ cm}$ (thỏa mãn $BC > BH$).'
               % (fmt_num(bh), fmt_num(bh), fmt_num(ab), fmt_num(cd), fmt_num(ab), fmt_num(hc),
                  fmt_num(p_bhc), fmt_num(p_bhc), fmt_num(bh), fmt_num(hc), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

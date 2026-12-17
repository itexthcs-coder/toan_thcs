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

def bt_dang13_p4_b2_c9_hh7(self):
    ang = random.choice([56, 64, 72])
    half_ang = ang // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (X) at (4.6,0);\n'
        '\\coordinate (Y) at (2.8,3.6);\n'
        '\\coordinate (M) at (2.6,1.1);\n'
        '\\coordinate (A) at (2.6,0);\n'
        '\\coordinate (B) at (1.82,2.34);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (D) at (2.5,3.21);\n'
        '\\draw[line width=1pt] (O)--(X) (O)--(Y) (O)--(M) (M)--(A) (M)--(B);\n'
        '\\draw[line width=1pt, dashed] (M)--(C) (M)--(D);\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (M) circle (1pt) node[right] {$M$};\n'
        '\\node[below right] at (X) {$x$};\n'
        '\\node[above] at (Y) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho góc nhọn $\\widehat{xOy} = %s^{\\circ}$. Lấy điểm $M$ nằm trên tia phân giác của $\\widehat{xOy}$ ($M \\neq O$). Kẻ $MA \\perp Ox$ tại $A$ và $MB \\perp Oy$ tại $B$. Lấy điểm $C \\in Ox$ ($C \\neq A$) và điểm $D \\in Oy$ ($D \\neq B$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính $\\widehat{OMA}$, chứng minh $MA = MB$ và $MA < OM$.\n'
        '\\item Chứng minh $MC + MD > MA + MB$.\n'
        '\\end{enumEX}'
        % (ang, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $OM$ là tia phân giác của $\\widehat{xOy} = %s^{\\circ}$ nên $\\widehat{MOA} = \\widehat{MOB} = %s^{\\circ}$.\\\\\n'
        'Trong $\\Delta OMA$ vuông tại $A$, ta có $\\widehat{OMA} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Hai tam giác vuông $\\Delta OMA$ và $\\Delta OMB$ có $OM$ chung và $\\widehat{MOA} = \\widehat{MOB}$, suy ra $\\Delta OMA = \\Delta OMB$ (cạnh huyền - góc nhọn), do đó $MA = MB$.\\\\\n'
        'Trong $\\Delta OMA$ vuông tại $A$, $MA$ là đường vuông góc còn $OM$ là đường xiên nên $MA < OM$.\n'
        '\\item Vì $MA \\perp Ox$ tại $A$ và $C \\in Ox$ ($C \\neq A$) nên $MC$ là đường xiên, suy ra $MC > MA$.\\\\\n'
        'Tương tự, vì $MB \\perp Oy$ tại $B$ và $D \\in Oy$ ($D \\neq B$) nên $MD > MB$.\\\\\n'
        'Cộng vế theo vế hai bất đẳng thức trên, ta được $MC + MD > MA + MB$.\n'
        '\\end{enumEX}'
        % (ang, half_ang, half_ang, 90 - half_ang)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang8_p4_b2_c9_hh7(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.8,0);\n'
        '\\coordinate (A) at (1.7,3.1);\n'
        '\\coordinate (D) at (3.24,1.56);\n'
        '\\coordinate (E) at (0.86,1.57);\n'
        '\\coordinate (H) at (1.7,0.88);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (C)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác nhọn $ABC$ có hai đường cao $BD$ ($D \\in AC$) và $CE$ ($E \\in AB$) cắt nhau tại điểm $H$ (nằm bên trong $\\Delta ABC$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $BD + CE < AB + AC$ và $BD + CE < 2BC$.\n'
        '\\item Chứng minh tổng khoảng cách từ điểm $H$ đến hai đường thẳng $AC$ và $AB$ nhỏ hơn $HB + HC$.\n'
        '\\end{enumEX}'
        % tikz
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABD$ vuông tại $D$, đường vuông góc $BD$ nhỏ hơn đường xiên $AB$, suy ra $BD < AB$.\\\\\n'
        'Trong $\\Delta ACE$ vuông tại $E$, đường vuông góc $CE$ nhỏ hơn đường xiên $AC$, suy ra $CE < AC$.\\\\\n'
        'Cộng vế theo vế thu được $BD + CE < AB + AC$.\\\\\n'
        'Mặt khác, trong $\\Delta BDC$ vuông tại $D$ có $BD < BC$, và trong $\\Delta CEB$ vuông tại $E$ có $CE < BC$. Cộng vế theo vế thu được $BD + CE < 2BC$.\n'
        '\\item Vì $HD \\perp AC$ tại $D$ và $HE \\perp AB$ tại $E$ nên khoảng cách từ $H$ đến $AC$ là $HD$, khoảng cách từ $H$ đến $AB$ là $HE$.\\\\\n'
        'Trong $\\Delta HDC$ vuông tại $D$, đường vuông góc $HD$ nhỏ hơn đường xiên $HC$, suy ra $HD < HC$.\\\\\n'
        'Trong $\\Delta HEB$ vuông tại $E$, đường vuông góc $HE$ nhỏ hơn đường xiên $HB$, suy ra $HE < HB$.\\\\\n'
        'Cộng vế theo vế hai bất đẳng thức trên suy ra $HD + HE < HB + HC$.\n'
        '\\end{enumEX}'
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

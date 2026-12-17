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

def bt_dang6_p4_b2_c9_hh7(self):
    ab = random.choice([4, 5, 6])
    bc = ab + random.choice([3, 4])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (4.2,2.5);\n'
        '\\coordinate (M) at (2.0,0);\n'
        '\\coordinate (N) at (4.2,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M) (A)--(C) (A)--(N);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Lấy điểm $M$ nằm giữa $B$ và $C$, điểm $N$ nằm giữa $C$ và $D$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm khoảng cách từ điểm $A$ đến đường thẳng $BC$ và khoảng cách từ điểm $C$ đến đường thẳng $AB$. So sánh hai khoảng cách đó.\n'
        '\\item Chứng minh $AB < AM < AC$ và $AD < AN < AC$, từ đó suy ra $AM + AN < 2AC$.\n'
        '\\end{enumEX}'
        % (ab, bc, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $ABCD$ là hình chữ nhật nên $AB \\perp BC$ tại $B$. Do đó khoảng cách từ $A$ đến $BC$ bằng $AB = %s\\text{ cm}$, và khoảng cách từ $C$ đến $AB$ bằng $CB = %s\\text{ cm}$.\\\\\n'
        'Vì $%s < %s$ nên khoảng cách từ $A$ đến $BC$ nhỏ hơn khoảng cách từ $C$ đến $AB$.\n'
        '\\item Từ $A$ đến $BC$, $AB$ là đường vuông góc còn $AM$ là đường xiên nên $AB < AM$. Trong $\\Delta ABM$ vuông tại $B$, góc $\\widehat{AMB}$ nhọn suy ra góc kề bù $\\widehat{AMC}$ tù, nên trong $\\Delta AMC$ có $AM < AC$. Vậy $AB < AM < AC$ $(1)$.\\\\\n'
        'Tương tự, từ $A$ đến $CD$ có $AD$ là đường vuông góc và $AN$ là đường xiên nên $AD < AN$, đồng thời trong $\\Delta ADN$ vuông tại $D$ có $\\widehat{AND}$ nhọn $\\Rightarrow \\widehat{ANC}$ tù $\\Rightarrow AN < AC$. Vậy $AD < AN < AC$ $(2)$.\\\\\n'
        'Từ $(1)$ và $(2)$ suy ra $AM < AC$ và $AN < AC$, cộng vế theo vế được $AM + AN < 2AC$.\n'
        '\\end{enumEX}'
        % (ab, bc, ab, bc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

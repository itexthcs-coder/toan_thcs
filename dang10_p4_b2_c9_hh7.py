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

def bt_dang10_p4_b2_c9_hh7(self):
    h = random.choice([4, 5, 6])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L1) at (-0.6,2.3);\n'
        '\\coordinate (R1) at (4.6,2.3);\n'
        '\\coordinate (L2) at (-0.6,0);\n'
        '\\coordinate (R2) at (4.6,0);\n'
        '\\coordinate (A) at (0.8,2.3);\n'
        '\\coordinate (C) at (3.6,2.3);\n'
        '\\coordinate (H) at (0.8,0);\n'
        '\\coordinate (M) at (2.1,0);\n'
        '\\coordinate (K) at (3.6,0);\n'
        '\\draw[line width=1pt] (L1)--(R1) (L2)--(R2) (A)--(H) (C)--(K) (A)--(M) (C)--(M);\n'
        '\\draw[line width=1pt, dashed] (A)--(K);\n'
        '\\draw[line width=1pt] (1.05,0)--(1.05,0.25)--(0.8,0.25) (3.35,0)--(3.35,0.25)--(3.6,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\node[left] at (L1) {$a$};\n'
        '\\node[left] at (L2) {$b$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai đường thẳng song song $a // b$. Từ hai điểm phân biệt $A, C$ trên $a$, hạ $AH \\perp b$ tại $H$ và $CK \\perp b$ tại $K$ ($H, K \\in b$). Biết $AH = %s\\text{ cm}$. Lấy điểm $M$ nằm giữa $H$ và $K$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nối $A$ với $K$, chứng minh $\\Delta AHK = \\Delta KCA$ (cạnh huyền - góc nhọn), từ đó tính độ dài $CK$.\n'
        '\\item Chứng minh $AM + CM > %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (h, tikz, 2 * h)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $AH \\perp b$ và $CK \\perp b$ nên $AH // CK$, đồng thời vì $a // b$ mà $CK \\perp b$ nên $CK \\perp a$ tại $C$, tức $\\widehat{ACK} = 90^{\\circ}$.\\\\\n'
        'Xét hai tam giác vuông $\\Delta AHK$ (vuông tại $H$) và $\\Delta KCA$ (vuông tại $C$):\\\\\n'
        '$AK$ là cạnh huyền chung;\\\\\n'
        '$\\widehat{KAC} = \\widehat{AKH}$ (hai góc so le trong vì $a // b$).\\\\\n'
        'Suy ra $\\Delta AHK = \\Delta KCA$ (cạnh huyền - góc nhọn). Do đó $CK = AH = %s\\text{ cm}$.\n'
        '\\item Vì $M$ nằm giữa $H$ và $K$ nên $M \\neq H$ và $M \\neq K$.\\\\\n'
        'Từ $A$ đến đường thẳng $b$, $AH$ là đường vuông góc còn $AM$ là đường xiên nên $AM > AH = %s\\text{ cm}$.\\\\\n'
        'Từ $C$ đến đường thẳng $b$, $CK$ là đường vuông góc còn $CM$ là đường xiên nên $CM > CK = %s\\text{ cm}$.\\\\\n'
        'Cộng vế theo vế hai bất đẳng thức trên ta được $AM + CM > %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (h, h, h, h, h, 2 * h)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

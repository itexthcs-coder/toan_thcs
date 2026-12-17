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

def bt_dang12_p4_b2_c9_hh7(self):
    bc = random.choice([8, 10, 12, 14])
    half_bc = bc // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (H) at (2.2,0);\n'
        '\\coordinate (A) at (2.2,3.0);\n'
        '\\coordinate (E) at (0.77,1.05);\n'
        '\\coordinate (F) at (3.63,1.05);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (H)--(E) (H)--(F);\n'
        '\\draw[line width=1pt] (2.45,0)--(2.45,0.25)--(2.2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (F) circle (1pt) node[above right] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác cân $ABC$ ($AB = AC$) có cạnh đáy $BC = %s\\text{ cm}$ và đường cao $AH$ ($H$ nằm giữa $B$ và $C$). Kẻ $HE \\perp AB$ ($E \\in AB$) và $HF \\perp AC$ ($F \\in AC$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $\\Delta AHB = \\Delta AHC$, từ đó tính độ dài $HB, HC$ và chứng minh $HE = HF$.\n'
        '\\item Chứng minh $HE + HF < BC$ và $HE < AH < AB$.\n'
        '\\end{enumEX}'
        % (bc, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét hai tam giác vuông $\\Delta AHB$ và $\\Delta AHC$ (vuông tại $H$) có $AB = AC$ và $AH$ chung, suy ra $\\Delta AHB = \\Delta AHC$ (cạnh huyền - cạnh góc vuông).\\\\\n'
        'Do đó $HB = HC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$ và $\\widehat{B} = \\widehat{C}$.\\\\\n'
        'Xét hai tam giác vuông $\\Delta HEB$ (vuông tại $E$) và $\\Delta HFC$ (vuông tại $F$) có $HB = HC$ và $\\widehat{B} = \\widehat{C}$, suy ra $\\Delta HEB = \\Delta HFC$ (cạnh huyền - góc nhọn), do đó $HE = HF$.\n'
        '\\item Trong $\\Delta HEB$ vuông tại $E$, $HE$ là đường vuông góc còn $HB$ là đường xiên nên $HE < HB = %s\\text{ cm}$.\\\\\n'
        'Tương tự trong $\\Delta HFC$ vuông tại $F$ có $HF < HC = %s\\text{ cm}$.\\\\\n'
        'Cộng vế theo vế suy ra $HE + HF < HB + HC = BC$.\\\\\n'
        'Ngoài ra, trong $\\Delta AHE$ vuông tại $E$ có $HE < AH$, và trong $\\Delta AHB$ vuông tại $H$ có $AH < AB$, nên $HE < AH < AB$.\n'
        '\\end{enumEX}'
        % (bc, half_bc, half_bc, half_bc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

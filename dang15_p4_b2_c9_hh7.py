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

def bt_dang15_p4_b2_c9_hh7(self):
    ab, bc, ca = random.choice([(6, 8, 9), (7, 9, 10), (5, 7, 8), (8, 10, 12)])
    P = ab + bc + ca

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.8,0);\n'
        '\\coordinate (A) at (1.7,3.1);\n'
        '\\coordinate (D) at (1.7,0);\n'
        '\\coordinate (E) at (3.24,1.56);\n'
        '\\coordinate (F) at (0.86,1.57);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\fill (F) circle (1pt) node[above left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác nhọn $ABC$ có độ dài các cạnh $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và ba đường cao $AD$ ($D \\in BC$), $BE$ ($E \\in AC$), $CF$ ($F \\in AB$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $2AD < AB + AC$.\n'
        '\\item Tương tự cho hai đường cao còn lại, từ đó chứng minh tổng độ dài ba đường cao của $\\Delta ABC$ nhỏ hơn $%s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (ab, bc, ca, tikz, P)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $AD \\perp BC$ tại $D$ nên $AD$ là đường vuông góc còn $AB, AC$ là các đường xiên kẻ từ $A$ đến đường thẳng $BC$.\\\\\n'
        'Suy ra $AD < AB$ và $AD < AC$. Cộng vế theo vế ta được $2AD < AB + AC$.\n'
        '\\item Chứng minh tương tự đối với hai đường cao $BE$ và $CF$, ta có:\\\\\\\\\n'
        '$2BE < BA + BC$ và $2CF < CA + CB$.\\\\\n'
        'Cộng vế theo vế cả ba bất đẳng thức vừa lập:\\\\\\\\\n'
        '$2(AD + BE + CF) < (AB + AC) + (BA + BC) + (CA + CB) = 2(AB + BC + CA)$.\\\\\n'
        'Chia cả hai vế cho $2$, suy ra $AD + BE + CF < AB + BC + CA = %s + %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (ab, bc, ca, P)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

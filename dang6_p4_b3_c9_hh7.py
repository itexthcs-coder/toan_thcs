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

def bt_dang6_p4_b3_c9_hh7(self):
    P = random.choice([20, 24, 28, 32])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.5,2.7);\n'
        '\\coordinate (D) at (2.4,0);\n'
        '\\coordinate (E) at (2.9,1.45);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (B)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$. Lấy điểm $D$ nằm giữa $B$ và $C$, điểm $E$ nằm giữa $A$ và $C$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $AD$ nhỏ hơn nửa chu vi $\\Delta ABC$ (tức là $AD < %s\\text{ cm}$).\n'
        '\\item Tương tự, chứng minh $AD + BE < %s\\text{ cm}$ và tìm giá trị nguyên lớn nhất có thể của độ dài $AD$.\n'
        '\\end{enumEX}'
        % (P, tikz, half_P, P)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta ABD$ và $\\Delta ACD$, ta có:\\\\\\\\\n'
        '$AD < AB + BD$ và $AD < AC + CD$.\\\\\n'
        'Cộng vế theo vế hai bất đẳng thức trên, ta được:\\\\\\\\\n'
        '$2AD < AB + AC + (BD + CD) = AB + AC + BC = %s\\text{ cm}$.\\\\\n'
        'Chia cả hai vế cho $2$, suy ra $AD < \\dfrac{%s}{2} = %s\\text{ cm}$ (nửa chu vi $\\Delta ABC$).\n'
        '\\item Chứng minh tương tự cho $\\Delta BAE$ và $\\Delta BCE$, ta cũng có $BE < \\dfrac{AB + BC + CA}{2} = %s\\text{ cm}$.\\\\\n'
        'Cộng hai bất đẳng thức $AD < %s$ và $BE < %s$, suy ra $AD + BE < %s\\text{ cm}$.\\\\\n'
        'Vì $AD < %s\\text{ cm}$, nếu $AD$ là số nguyên thì giá trị lớn nhất có thể của $AD$ là $%s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (P, P, half_P, half_P, half_P, half_P, P, half_P, half_P - 1)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

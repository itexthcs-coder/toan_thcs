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

def bt_dang8_p4_b3_c9_hh7(self):
    P = random.choice([24, 28, 32, 36])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.2,0.3);\n'
        '\\coordinate (C) at (3.4,2.8);\n'
        '\\coordinate (D) at (0.6,2.4);\n'
        '\\coordinate (O) at (1.92,1.38);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (O) circle (1pt) node[above] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tứ giác $ABCD$ có chu vi bằng $%s\\text{ cm}$, hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $AC < %s\\text{ cm}$ và $BD < %s\\text{ cm}$, từ đó suy ra $AC + BD < %s\\text{ cm}$.\n'
        '\\item Xét bốn tam giác $OAB, OBC, OCD, ODA$ để chứng minh $AC + BD > %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (P, tikz, half_P, half_P, P, half_P)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$ và $\\Delta ADC$, ta có $AC < AB + BC$ và $AC < AD + DC$.\\\\\n'
        'Cộng vế theo vế thu được $2AC < AB + BC + CD + DA = %s\\text{ cm} \\Rightarrow AC < %s\\text{ cm}$.\\\\\n'
        'Chứng minh tương tự đối với $\\Delta ABD$ và $\\Delta CBD$, ta cũng có $BD < %s\\text{ cm}$.\\\\\n'
        'Cộng hai bất đẳng thức trên lại suy ra $AC + BD < %s\\text{ cm}$.\n'
        '\\item Áp dụng bất đẳng thức tam giác cho bốn tam giác $OAB, OBC, OCD, ODA$, ta có:\\\\\\\\\n'
        '$OA + OB > AB$; $OB + OC > BC$; $OC + OD > CD$; $OD + OA > DA$.\\\\\n'
        'Cộng vế theo vế bốn bất đẳng thức trên, lưu ý $OA + OC = AC$ và $OB + OD = BD$, ta được:\\\\\\\\\n'
        '$2(AC + BD) > AB + BC + CD + DA = %s\\text{ cm} \\Rightarrow AC + BD > %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (P, half_P, half_P, P, P, half_P)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

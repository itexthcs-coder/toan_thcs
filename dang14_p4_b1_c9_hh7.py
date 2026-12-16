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

def bt_dang14_p4_b1_c9_hh7(self):
    ang_A = random.choice([54, 62, 68, 74])
    ang_ABD = 90 - ang_A

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.0,0);\n'
        '\\coordinate (A) at (1.8,3.2);\n'
        '\\coordinate (D) at (3.24,1.76);\n'
        '\\coordinate (E) at (0.86,1.54);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (C)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác nhọn $ABC$ có $\\widehat{A} = %s^{\\circ}$. Kẻ các đường cao $BD$ ($D \\in AC$) và $CE$ ($E \\in AB$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo các góc $\\widehat{ABD}$ và $\\widehat{ACE}$. Chứng minh $BD + CE < 2BC$.\n'
        '\\item Chứng minh tổng độ dài hai đường cao $BD + CE$ nhỏ hơn $AB + AC$.\n'
        '\\end{enumEX}'
        % (ang_A, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABD$ vuông tại $D$, ta có $\\widehat{ABD} = 90^{\\circ} - \\widehat{A} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Tương tự, trong $\\Delta ACE$ vuông tại $E$, ta có $\\widehat{ACE} = 90^{\\circ} - \\widehat{A} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Xét $\\Delta BDC$ vuông tại $D$, cạnh huyền $BC$ là cạnh lớn nhất nên $BD < BC$.\\\\\n'
        'Xét $\\Delta CEB$ vuông tại $E$, cạnh huyền $BC$ là cạnh lớn nhất nên $CE < BC$.\\\\\n'
        'Cộng vế theo vế hai bất đẳng thức trên, ta được $BD + CE < 2BC$.\n'
        '\\item Xét $\\Delta ABD$ vuông tại $D$, cạnh huyền $AB$ đối diện góc vuông là cạnh lớn nhất nên $BD < AB$ $(1)$.\\\\\n'
        'Xét $\\Delta ACE$ vuông tại $E$, cạnh huyền $AC$ đối diện góc vuông là cạnh lớn nhất nên $CE < AC$ $(2)$.\\\\\n'
        'Cộng vế theo vế $(1)$ và $(2)$, ta được $BD + CE < AB + AC$.\n'
        '\\end{enumEX}'
        % (ang_A, ang_ABD, ang_A, ang_ABD)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

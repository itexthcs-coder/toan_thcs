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

def bt_dang12_p4_b1_c9_hh7(self):
    ang_A = random.choice([48, 56, 68, 84, 100])
    ang_BC = (180 - ang_A) // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (D) at (1.5,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (E) at (5.4,0);\n'
        '\\coordinate (A) at (1.8,2.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(E) (A)--(D) (A)--(C) (A)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ cân tại $A$ có $\\widehat{A} = %s^{\\circ}$. Lấy điểm $D$ nằm giữa $B$ và $C$, và lấy điểm $E$ trên tia đối của tia $CB$ ($E \\neq C$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính $\\widehat{B}, \\widehat{C}$ và chứng minh $AD < AB$.\n'
        '\\item Chứng minh $AE > AC$, từ đó suy ra $AD < AB < AE$.\n'
        '\\end{enumEX}'
        % (ang_A, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{B} = \\widehat{C} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
        'Xét $\\Delta ADC$, góc $\\widehat{ADB}$ là góc ngoài tại đỉnh $D$, nên $\\widehat{ADB} = \\widehat{C} + \\widehat{CAD} > \\widehat{C}$.\\\\\n'
        'Mà $\\widehat{C} = \\widehat{B}$, suy ra $\\widehat{ADB} > \\widehat{B}$.\\\\\n'
        'Trong $\\Delta ABD$, từ $\\widehat{ADB} > \\widehat{B}$ ta suy ra $AB > AD$, hay $AD < AB$ (theo định lí quan hệ giữa góc và cạnh đối diện).\n'
        '\\item Xét $\\Delta ACE$, góc $\\widehat{ACB}$ là góc ngoài tại đỉnh $C$, nên $\\widehat{ACB} = \\widehat{E} + \\widehat{CAE} > \\widehat{E}$.\\\\\n'
        'Xét $\\Delta ABE$ có $\\widehat{ABE} = \\widehat{B} = \\widehat{ACB} > \\widehat{E}$ (hoặc xét $\\widehat{ACE} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$ là góc tù trong $\\Delta ACE$).\\\\\n'
        'Áp dụng định lí quan hệ giữa góc và cạnh đối diện trong $\\Delta ACE$ (góc $\\widehat{ACE}$ là góc tù nên cạnh $AE$ lớn nhất), ta có $AE > AC$.\\\\\n'
        'Vì $AB = AC$ và $AD < AB$ nên suy ra $AD < AB < AE$.\n'
        '\\end{enumEX}'
        % (ang_A, ang_BC, ang_BC, 180 - ang_BC)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

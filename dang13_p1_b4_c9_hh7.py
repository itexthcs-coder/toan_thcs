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

def bt_dang13_p1_b4_c9_hh7(self):
    ang_A = random.choice([60, 70, 80, 100, 120])
    ang_BIC = 90 + ang_A // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.7,2.4);\n'
        '\\coordinate (I) at (1.9,0.9);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(I)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Gọi $I$ là điểm đồng quy của ba đường phân giác trong $\\Delta ABC$, biết $\\widehat{BAC} = %s^{\\circ}$ (như hình vẽ). Số đo góc $\\widehat{BIC}$ bằng bao nhiêu? %s' % (ang_A, tikz))
    da = '$%s^{\\circ}$' % ang_BIC
    distractors = [
        '$%s^{\\circ}$' % (ang_BIC + 15),
        '$%s^{\\circ}$' % (ang_A),
        '$%s^{\\circ}$' % (ang_BIC - 15)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong $\\Delta ABC$ có $\\widehat{B} + \\widehat{C} = 180^{\\circ} - \\widehat{BAC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$. Vì $BI, CI$ là các đường phân giác nên $\\widehat{IBC} + \\widehat{ICB} = \\dfrac{\\widehat{B} + \\widehat{C}}{2} = %s^{\\circ}$. Vậy $\\widehat{BIC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.'
               % (ang_A, 180 - ang_A, (180 - ang_A) // 2, (180 - ang_A) // 2, ang_BIC))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

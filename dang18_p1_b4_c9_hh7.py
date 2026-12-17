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

def bt_dang18_p1_b4_c9_hh7(self):
    d = random.choice([Decimal('2.5'), Decimal('3.2'), Decimal('4.1'), Decimal('5')])
    S = 3 * d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.5,2.6);\n'
        '\\coordinate (I) at (1.72,0.92);\n'
        '\\coordinate (P) at (1.72,0);\n'
        '\\coordinate (Q) at (2.37,1.81);\n'
        '\\coordinate (R) at (0.86,1.49);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(I) (C)--(I) (I)--(P) (I)--(Q) (I)--(R);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above left] {$I$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[above right] {$Q$};\n'
        '\\fill (R) circle (1pt) node[above left] {$R$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Trong $\\Delta ABC$, hai đường phân giác của góc $B$ và góc $C$ cắt nhau tại $I$. Kẻ $IP \\perp BC$ ($P \\in BC$), $IQ \\perp AC$ ($Q \\in AC$) và $IR \\perp AB$ ($R \\in AB$). Biết $IP + IQ + IR = %s\\text{ cm}$, độ dài đoạn thẳng $IR$ bằng bao nhiêu? %s'
                     % (fmt_num(S), tikz))
    da = '$%s\\text{ cm}$' % fmt_num(d)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(2 * d),
        '$%s\\text{ cm}$' % fmt_num(S / Decimal(2)),
        '$%s\\text{ cm}$' % fmt_num(S)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $I$ là giao điểm hai đường phân giác của $\\Delta ABC$ nên $I$ cũng là giao điểm ba đường phân giác và cách đều ba cạnh: $IP = IQ = IR$. Suy ra $3 \\cdot IR = %s \\Rightarrow IR = \\dfrac{%s}{3} = %s\\text{ cm}$.'
               % (fmt_num(S), fmt_num(S), fmt_num(d)))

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

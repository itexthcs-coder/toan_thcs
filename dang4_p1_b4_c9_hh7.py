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

def bt_dang4_p1_b4_c9_hh7(self):
    A, B, C, D = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'E')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.5,2.7);\n'
        '\\coordinate (D) at (1.85,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (A, B, C, D)
    )

    noidungcauhoi = ('Cho $\\Delta %s%s%s$, biết tia $%s%s$ nằm giữa hai tia $%s%s, %s%s$ ($%s \\in %s%s$) sao cho $\\widehat{%s%s%s} = \\widehat{%s%s%s}$. Đoạn thẳng $%s%s$ được gọi là gì của $\\Delta %s%s%s$? %s'
                     % (A, B, C, A, D, A, B, A, C, D, B, C, B, A, D, C, A, D, A, D, A, B, C, tikz))
    da = 'Đường phân giác xuất phát từ đỉnh $%s$' % A
    distractors = [
        'Đường trung tuyến xuất phát từ đỉnh $%s$' % A,
        'Đường cao hạ từ đỉnh $%s$' % A,
        'Đường trung trực của cạnh $%s%s$' % (B, C)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong $\\Delta %s%s%s$, vì tia $%s%s$ là tia phân giác của góc $%s$ cắt cạnh $%s%s$ tại $%s$ nên đoạn thẳng $%s%s$ gọi là đường phân giác (xuất phát từ đỉnh $%s$) của $\\Delta %s%s%s$.'
               % (A, B, C, A, D, A, B, C, D, A, D, A, A, B, C))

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

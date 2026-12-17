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

def bt_dang5_p1_b2_c9_hh7(self):
    # Dạng 5: Xác định đoạn ngắn nhất trong hình vẽ gồm đường vuông góc và nhiều đường xiên
    A, H, B, C, D, d = random.choice([
        ('A', 'H', 'B', 'C', 'D', 'd'),
        ('S', 'H', 'M', 'N', 'P', 'a'),
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.2,0);\n'
        '\\coordinate (R) at (4.2,0);\n'
        '\\coordinate (B) at (-1.4,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (C) at (1.5,0);\n'
        '\\coordinate (D) at (3.2,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(B) (A)--(H) (A)--(C) (A)--(D);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (H) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\node[above right] at (R) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (A, B, H, C, D, d)
    )

    noidungcauhoi = ('Quan sát hình vẽ sau, biết $%s%s \\perp %s$ tại $%s$ và ba điểm $%s, %s, %s$ nằm trên đường thẳng $%s$ (khác $%s$). Trong các đoạn thẳng $%s%s, %s%s, %s%s, %s%s$, đoạn thẳng nào ngắn nhất? %s'
                     % (A, H, d, H, B, C, D, d, H, A, B, A, H, A, C, A, D, tikz))
    da = 'Đoạn thẳng $%s%s$' % (A, H)
    distractors = ['Đoạn thẳng $%s%s$' % (A, B), 'Đoạn thẳng $%s%s$' % (A, C), 'Đoạn thẳng $%s%s$' % (A, D)]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Từ điểm $%s$ nằm ngoài đường thẳng $%s$, $%s%s$ là đường vuông góc còn $%s%s, %s%s, %s%s$ là các đường xiên. Theo định lí quan hệ giữa đường vuông góc và đường xiên, đường vuông góc $%s%s$ là đường ngắn nhất.'
               % (A, d, A, H, A, B, A, C, A, D, A, H))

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

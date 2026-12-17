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

def bt_dang16_p1_b4_c9_hh7(self):
    ang_B = random.choice([38, 42, 46])
    ang_C = random.choice([26, 30, 34])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (2.8,2.6);\n'
        '\\coordinate (M) at (3.6,1.3);\n'
        '\\coordinate (N) at (1.4,1.3);\n'
        '\\coordinate (G) at (2.4,0.87);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M) (C)--(N);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[above left] {$N$};\n'
        '\\fill (G) circle (1pt) node[above] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $BM$ ($M \\in AC$) và $CN$ ($N \\in AB$) cắt nhau tại $G$ (như hình vẽ). Biết $\\widehat{GBC} = %s^{\\circ}$ và $\\widehat{GCB} = %s^{\\circ}$. Khẳng định nào sau đây \\textbf{đúng}? %s'
                     % (ang_B, ang_C, tikz))
    da = '$BM < CN$'
    distractors = ['$BM > CN$', '$BM = CN$', '$GB > GC$']
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong $\\Delta GBC$, vì $\\widehat{GBC} = %s^{\\circ} > %s^{\\circ} = \\widehat{GCB}$ nên theo quan hệ góc và cạnh đối diện ta có $GC > GB$. Mà $GB = \\dfrac{2}{3}BM$ và $GC = \\dfrac{2}{3}CN$, suy ra $\\dfrac{2}{3}CN > \\dfrac{2}{3}BM$, tức là $CN > BM$ hay $BM < CN$.'
               % (ang_B, ang_C))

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

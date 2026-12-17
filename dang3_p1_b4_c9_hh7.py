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

def bt_dang3_p1_b4_c9_hh7(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.6,2.8);\n'
        '\\coordinate (M) at (2.2,0);\n'
        '\\coordinate (N) at (3.0,1.4);\n'
        '\\coordinate (P) at (0.8,1.4);\n'
        '\\coordinate (G) at (2.0,0.93);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M) (B)--(N) (C)--(P);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[above left] {$P$};\n'
        '\\fill (G) circle (1pt) node[above left] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    pair = random.choice([('GA', 'MA', 'GM'), ('GB', 'NB', 'GN'), ('GC', 'PC', 'GP')])
    g_top, med, g_bot = pair

    noidungcauhoi = ('Cho $\\Delta ABC$ có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$ (như hình vẽ). Khẳng định nào sau đây \\textbf{đúng}? %s' % tikz)
    da = '$%s = \\dfrac{2}{3}%s$ và $%s = 2%s$' % (g_top, med, g_top, g_bot)
    distractors = [
        '$%s = \\dfrac{1}{3}%s$ và $%s = 2%s$' % (g_top, med, g_top, g_bot),
        '$%s = \\dfrac{2}{3}%s$ và $%s = 2%s$' % (g_bot, med, g_bot, g_top),
        '$%s = \\dfrac{1}{2}%s$ và $%s = \\dfrac{1}{2}%s$' % (g_top, med, g_bot, med)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $G$ là trọng tâm của $\\Delta ABC$ nên $%s = \\dfrac{2}{3}%s$, suy ra $%s = %s - %s = \\dfrac{1}{3}%s$, do đó $%s = 2%s$.'
               % (g_top, med, g_bot, med, g_top, med, g_top, g_bot))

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

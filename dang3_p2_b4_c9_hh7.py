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

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang3_p2_b4_c9_hh7(self):
    m = random.choice([6, 9, 12])
    gm = m // 3
    gb = 2 * gm

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (D) at (2.0,0);\n'
        '\\coordinate (A) at (2.0,3.2);\n'
        '\\coordinate (M) at (3.0,1.6);\n'
        '\\coordinate (N) at (1.0,1.6);\n'
        '\\coordinate (G) at (2.0,1.07);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M) (C)--(N) (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[above left] {$N$};\n'
        '\\fill (G) circle (1pt) node[above left] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$ có ba đường trung tuyến $AD, BM, CN$ ($D \\in BC, M \\in AC, N \\in AB$) đồng quy tại trọng tâm $G$, biết $BM = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s' % (m, tikz))

    list_nb_da_1 = [
        '\\True $\\Delta ABM = \\Delta ACN$ (cạnh - góc - cạnh), suy ra $CN = BM = %s\\text{ cm}$' % m,
        '$CN$ khác độ dài $BM$'
    ]
    loigiai_nb_1 = ('Vì $\\Delta ABC$ cân tại $A$ nên $AB = AC$ và $AM = AN = \\dfrac{AB}{2}$. Xét $\\Delta ABM$ và $\\Delta ACN$ có $AB = AC$, $\\widehat{A}$ chung, $AM = AN$, suy ra $\\Delta ABM = \\Delta ACN$ (c.g.c) $\\Rightarrow CN = BM = %s\\text{ cm}$.' % m)

    list_th_da_1 = [
        '\\True $GB = GC = %s\\text{ cm}$ và $GM = GN = %s\\text{ cm}$' % (gb, gm),
        '$GB = %s\\text{ cm}$ và $GC = %s\\text{ cm}$' % (gb, gm)
    ]
    loigiai_th_1 = ('Vì $G$ là trọng tâm và $BM = CN = %s\\text{ cm}$ nên $GB = GC = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$ và $GM = GN = %s\\text{ cm}$.' % (m, m, gb, gm))

    list_vd_da_1 = [
        '\\True $\\Delta GBC$ là tam giác cân tại $G$',
        '$\\Delta GBC$ không thể là tam giác cân'
    ]
    loigiai_vd_1 = ('Vì $GB = GC = %s\\text{ cm}$ nên $\\Delta GBC$ cân tại $G$.' % gb)

    list_vdc_da_1 = [
        '\\True Đường trung tuyến $AD$ đi qua $G$ và $AD \\perp BC$ tại $D$',
        'Đường trung tuyến $AD$ không đi qua điểm $G$'
    ]
    loigiai_vdc_1 = ('Vì ba đường trung tuyến đồng quy tại $G$ nên $AD$ đi qua $G$. Đồng thời $\\Delta ABD = \\Delta ACD$ (c.c.c) $\\Rightarrow \\widehat{ADB} = \\widehat{ADC} = 90^{\\circ}$, hay $AD \\perp BC$.')
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip(answers, [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

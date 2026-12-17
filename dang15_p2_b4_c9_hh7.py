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

def bt_dang15_p2_b4_c9_hh7(self):
    bn = random.choice([9, 12, 15])
    cp = random.choice([12, 15, 18])
    gn, gp = bn // 3, cp // 3

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (A) at (1.8,3.0);\n'
        '\\coordinate (N) at (3.2,1.5);\n'
        '\\coordinate (P) at (0.9,1.5);\n'
        '\\coordinate (G) at (2.13,1.0);\n'
        '\\coordinate (E) at (1.07,0.5);\n'
        '\\coordinate (F) at (3.37,0.5);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(N) (C)--(P);\n'
        '\\draw[line width=1pt, dashed] (E)--(F) (N)--(P);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[above left] {$P$};\n'
        '\\fill (G) circle (1pt) node[above] {$G$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$};\n'
        '\\fill (F) circle (1pt) node[below] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $BN = %s\\text{ cm}$ và $CP = %s\\text{ cm}$ cắt nhau tại trọng tâm $G$. Gọi $E$ là trung điểm của $GB$ và $F$ là trung điểm của $GC$. Xét tính đúng sai của các khẳng định sau: %s' % (bn, cp, tikz))

    list_nb_da_1 = [
        '\\True $BE = EG = GN = %s\\text{ cm}$' % gn,
        '$EG$ lớn hơn $GN$'
    ]
    loigiai_nb_1 = ('Vì $G$ là trọng tâm nên $GN = \\dfrac{1}{3}BN = %s\\text{ cm}$ và $GB = 2GN = %s\\text{ cm}$. Mà $E$ là trung điểm $GB$ nên $BE = EG = %s\\text{ cm} = GN$.' % (gn, 2 * gn, gn))

    list_th_da_1 = [
        '\\True $G$ là trung điểm của đoạn thẳng $EN$ và cũng là trung điểm của đoạn thẳng $FP$',
        '$G$ không phải là trung điểm của đoạn thẳng $EN$'
    ]
    loigiai_th_1 = ('Vì $EG = GN = %s\\text{ cm}$ và $G$ nằm giữa $E, N$ nên $G$ là trung điểm $EN$. Tương tự $CF = FG = GP = %s\\text{ cm}$ nên $G$ là trung điểm $FP$.' % (gn, gp))

    list_vd_da_1 = [
        '\\True $\\Delta GEF = \\Delta GNP$ (cạnh - góc - cạnh), suy ra $EF = NP$',
        '$\\Delta GEF$ và $\\Delta GNP$ không bằng nhau'
    ]
    loigiai_vd_1 = ('Xét $\\Delta GEF$ và $\\Delta GNP$ có $GE = GN$, $\\widehat{EGF} = \\widehat{NGP}$ (đối đỉnh), $GF = GP$, suy ra $\\Delta GEF = \\Delta GNP$ (c.g.c), nên $EF = NP$.')

    list_vdc_da_1 = [
        '\\True Chu vi $\\Delta GEF$ bằng chu vi $\\Delta GNP$ và lớn hơn $0$',
        'Chu vi $\\Delta GEF$ bằng một nửa chu vi $\\Delta GNP$'
    ]
    loigiai_vdc_1 = ('Vì $\\Delta GEF = \\Delta GNP$ nên hai tam giác có chu vi bằng nhau.')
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

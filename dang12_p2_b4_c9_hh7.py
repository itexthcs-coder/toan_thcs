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

def bt_dang12_p2_b4_c9_hh7(self):
    # Scaled 3-4-5 halves: (5, 6, 4), (10, 12, 8), (15, 18, 12)
    ab, bc, am = random.choice([(5, 6, 4), (10, 12, 8), (15, 18, 12)])
    ga = Fraction(2 * am, 3)
    gm = Fraction(am, 3)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (M) at (2.0,0);\n'
        '\\coordinate (A) at (2.0,2.7);\n'
        '\\coordinate (G) at (2.0,0.9);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (G) circle (1pt) node[right] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$ có $AB = AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và đường trung tuyến $AM = %s\\text{ cm}$ ($M \\in BC$). Gọi $G$ là trọng tâm và $I$ là giao điểm ba đường phân giác của $\\Delta ABC$. Xét tính đúng sai của các khẳng định sau: %s' % (ab, bc, am, tikz))

    list_nb_da_1 = [
        '\\True Đường trung tuyến $AM$ cũng là đường phân giác xuất phát từ $A$ và $AM \\perp BC$',
        'Đường trung tuyến $AM$ không vuông góc với $BC$'
    ]
    loigiai_nb_1 = ('Vì $\\Delta ABC$ cân tại $A$ nên $\\Delta ABM = \\Delta ACM$ (c.c.c), suy ra $\\widehat{BAM} = \\widehat{CAM}$ ($AM$ là phân giác) và $\\widehat{AMB} = \\widehat{AMC} = 90^{\\circ}$ ($AM \\perp BC$).')

    list_th_da_1 = [
        '\\True Điểm $I$ nằm trên đoạn thẳng $AM$',
        'Điểm $I$ nằm ngoài đoạn thẳng $AM$'
    ]
    loigiai_th_1 = ('Vì $AM$ là đường phân giác xuất phát từ đỉnh $A$ nên giao điểm $I$ của ba đường phân giác phải nằm trên $AM$.')

    list_vd_da_1 = [
        '\\True $GA = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (fmt_num(ga), fmt_num(gm)),
        '$GA = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (am // 2, am // 2)
    ]
    loigiai_vd_1 = ('Vì $G$ là trọng tâm nên $GA = \\dfrac{2}{3}AM = %s\\text{ cm}$ và $GM = \\dfrac{1}{3}AM = %s\\text{ cm}$.' % (fmt_num(ga), fmt_num(gm)))

    list_vdc_da_1 = [
        '\\True Khoảng cách từ trọng tâm $G$ đến đường thẳng $BC$ bằng $%s\\text{ cm}$' % fmt_num(gm),
        'Khoảng cách từ trọng tâm $G$ đến đường thẳng $BC$ bằng $%s\\text{ cm}$' % fmt_num(ga)
    ]
    loigiai_vdc_1 = ('Vì $GM \\perp BC$ tại $M$ nên khoảng cách từ $G$ đến $BC$ bằng $GM = %s\\text{ cm}$.' % fmt_num(gm))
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

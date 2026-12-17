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

def bt_dang1_p2_b4_c9_hh7(self):
    am = random.choice([9, 12, 15])
    gn = random.choice([2, 3, 4])
    gc = random.choice([6, 8, 10])
    ga, gm = am * 2 // 3, am // 3
    gb, bn = 2 * gn, 3 * gn
    gp, cp = gc // 2, gc * 3 // 2
    sum_g = ga + gb + gc
    sum_m = am + bn + cp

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

    noidungcauhoi = ('Cho $\\Delta ABC$ có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$, biết $AM = %s\\text{ cm}$, $GN = %s\\text{ cm}$ và $GC = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (am, gn, gc, tikz))

    list_nb_da_1 = [
        '\\True $GA = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (ga, gm),
        '$GA = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (gm, ga)
    ]
    loigiai_nb_1 = ('Vì $G$ là trọng tâm nên $GA = \\dfrac{2}{3}AM = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$ và $GM = \\dfrac{1}{3}AM = %s\\text{ cm}$.' % (am, ga, gm))

    list_th_da_1 = [
        '\\True $GB = %s\\text{ cm}$ và $BN = %s\\text{ cm}$' % (gb, bn),
        '$GB = %s\\text{ cm}$ và $BN = %s\\text{ cm}$' % (bn, gb * 2)
    ]
    loigiai_th_1 = ('Vì $G$ là trọng tâm nên $GB = 2GN = 2 \\cdot %s = %s\\text{ cm}$ và $BN = 3GN = 3 \\cdot %s = %s\\text{ cm}$.' % (gn, gb, gn, bn))

    list_vd_da_1 = [
        '\\True $GP = %s\\text{ cm}$ và $CP = %s\\text{ cm}$' % (gp, cp),
        '$GP = %s\\text{ cm}$ và $CP = %s\\text{ cm}$' % (gp, gc + gp + 2)
    ]
    loigiai_vd_1 = ('Ta có $GP = \\dfrac{1}{2}GC = \\dfrac{%s}{2} = %s\\text{ cm}$ và $CP = GC + GP = %s + %s = %s\\text{ cm}$.' % (gc, gp, gc, gp, cp))

    list_vdc_da_1 = [
        '\\True Tổng $GA + GB + GC = %s\\text{ cm}$ bằng $\\dfrac{2}{3}(AM + BN + CP)$' % sum_g,
        'Tổng $GA + GB + GC$ bằng $\\dfrac{1}{3}(AM + BN + CP)$'
    ]
    loigiai_vdc_1 = ('Ta có $GA + GB + GC = %s + %s + %s = %s\\text{ cm}$, bằng $\\dfrac{2}{3}(%s + %s + %s) = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.' % (ga, gb, gc, sum_g, am, bn, cp, sum_m, sum_g))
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

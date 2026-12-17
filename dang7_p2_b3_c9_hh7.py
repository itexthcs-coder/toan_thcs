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

def bt_dang7_p2_b3_c9_hh7(self):
    ab, ac = random.choice([(6, 10), (8, 12), (7, 11)])
    half_diff = (ac - ab) // 2
    half_sum = (ab + ac) // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.8);\n'
        '\\coordinate (B) at (-1.8,0);\n'
        '\\coordinate (C) at (3.4,0);\n'
        '\\coordinate (M) at (0.8,0);\n'
        '\\coordinate (D) at (1.6,-2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và $M$ là trung điểm của $BC$. Trên tia đối của tia $MA$, lấy điểm $D$ sao cho $MD = MA$. Xét tính đúng sai của các khẳng định sau: %s' % (ab, ac, tikz))

    list_nb_da_1 = [
        '\\True $\\Delta ABM = \\Delta DCM$ (cạnh - góc - cạnh), suy ra $CD = %s\\text{ cm}$' % ab,
        '$\\Delta ABM = \\Delta DCM$, suy ra $CD = %s\\text{ cm}$' % ac
    ]
    loigiai_nb_1 = ('Xét $\\Delta ABM$ và $\\Delta DCM$ có $MB = MC$, $\\widehat{AMB} = \\widehat{DMC}$ (đối đỉnh) và $MA = MD$, suy ra $\\Delta ABM = \\Delta DCM$ (c.g.c), nên $CD = AB = %s\\text{ cm}$.' % ab)

    list_th_da_1 = [
        '\\True Trong $\\Delta ACD$, ta có $AD < %s\\text{ cm}$ nên $AM < %s\\text{ cm}$' % (ab + ac, half_sum),
        'Trong $\\Delta ACD$, ta có $AD > %s\\text{ cm}$ nên $AM > %s\\text{ cm}$' % (ab + ac, half_sum)
    ]
    loigiai_th_1 = ('Áp dụng bất đẳng thức tam giác trong $\\Delta ACD$: $AD < AC + CD = %s + %s = %s\\text{ cm}$. Vì $AD = 2AM$ nên $AM < %s\\text{ cm}$.' % (ac, ab, ab + ac, half_sum))

    list_vd_da_1 = [
        '\\True Độ dài đường trung tuyến $AM$ luôn lớn hơn $%s\\text{ cm}$' % half_diff,
        'Độ dài đường trung tuyến $AM$ có thể nhỏ hơn $%s\\text{ cm}$' % half_diff
    ]
    loigiai_vd_1 = ('Trong $\\Delta ACD$ còn có $AD > AC - CD = %s - %s = %s\\text{ cm}$, suy ra $2AM > %s \\Rightarrow AM > %s\\text{ cm}$.' % (ac, ab, ac - ab, ac - ab, half_diff))

    list_vdc_da_1 = [
        '\\True Tổng độ dài ba đường trung tuyến của một tam giác bất kì luôn nhỏ hơn chu vi tam giác đó',
        'Tổng độ dài ba đường trung tuyến của một tam giác luôn lớn hơn chu vi tam giác đó'
    ]
    loigiai_vdc_1 = ('Chứng minh tương tự cho hai trung tuyến còn lại $BN, CP$: $AM < \\dfrac{AB+AC}{2}$, $BN < \\dfrac{BA+BC}{2}$, $CP < \\dfrac{CA+CB}{2}$. Cộng vế theo vế suy ra $AM + BN + CP < AB + BC + CA$.')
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

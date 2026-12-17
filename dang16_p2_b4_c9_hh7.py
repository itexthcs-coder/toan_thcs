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

def bt_dang16_p2_b4_c9_hh7(self):
    bn = random.choice([9, 12, 15])
    gm = random.choice([3, 4, 5])
    gb, gn = 2 * bn // 3, bn // 3
    ga, am = 2 * gm, 3 * gm

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (A) at (1.5,2.4);\n'
        '\\coordinate (M) at (2.3,0);\n'
        '\\coordinate (N) at (3.05,1.2);\n'
        '\\coordinate (P) at (0.75,1.2);\n'
        '\\coordinate (G) at (2.03,0.8);\n'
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

    noidungcauhoi = ('Bạn Lan cắt một miếng bìa cứng hình $\\Delta ABC$, vẽ hai đường trung tuyến $BN = %s\\text{ cm}$ ($N \\in AC$) và $CP$ ($P \\in AB$) cắt nhau tại $G$. Kẻ tia $AG$ cắt $BC$ tại $M$, biết $GM = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s' % (bn, gm, tikz))

    list_nb_da_1 = [
        '\\True Điểm $G$ là trọng tâm của miếng bìa và nếu đặt miếng bìa lên giá nhọn tại $G$ thì miếng bìa nằm thăng bằng',
        'Điểm $G$ là trung điểm cạnh $BC$'
    ]
    loigiai_nb_1 = ('Vì $G$ là giao điểm hai đường trung tuyến $BN, CP$ nên $G$ là trọng tâm của miếng bìa $\\Delta ABC$ (Vận dụng 1 SGK).')

    list_th_da_1 = [
        '\\True $M$ là trung điểm của cạnh $BC$',
        '$M$ không phải là trung điểm của $BC$'
    ]
    loigiai_th_1 = ('Vì ba đường trung tuyến đồng quy tại $G$ nên đường thẳng đi qua đỉnh $A$ và trọng tâm $G$ phải là đường trung tuyến xuất phát từ $A$, do đó $M$ là trung điểm $BC$.')

    list_vd_da_1 = [
        '\\True Khoảng cách từ trọng tâm $G$ đến đỉnh $A$ là $%s\\text{ cm}$ và đường trung tuyến $AM = %s\\text{ cm}$' % (ga, am),
        'Đường trung tuyến $AM = %s\\text{ cm}$' % (2 * gm)
    ]
    loigiai_vd_1 = ('Vì $G$ là trọng tâm nên $GA = 2GM = 2 \\cdot %s = %s\\text{ cm}$ và $AM = 3GM = %s\\text{ cm}$.' % (gm, ga, am))

    list_vdc_da_1 = [
        '\\True $GB = %s\\text{ cm}$ và $GN = %s\\text{ cm}$' % (gb, gn),
        '$GB = %s\\text{ cm}$ và $GN = %s\\text{ cm}$' % (gn, gb)
    ]
    loigiai_vdc_1 = ('Vì $BN = %s\\text{ cm}$ nên $GB = \\dfrac{2}{3}BN = %s\\text{ cm}$ và $GN = \\dfrac{1}{3}BN = %s\\text{ cm}$.' % (bn, gb, gn))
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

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

def bt_dang3_p2_b2_c9_hh7(self):
    a = random.choice([3, 4, 5, 6])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.6);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.6,0);\n'
        '\\coordinate (D) at (2.6,2.6);\n'
        '\\coordinate (M) at (1.5,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M) (A)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$ và một điểm $M$ tùy ý nằm trên các cạnh của hình vuông. Xét tính đúng sai của các khẳng định sau: %s' % (a, tikz))

    list_nb_da_1 = [
        '\\True Trong bốn đỉnh của hình vuông, các đỉnh cách đều hai điểm $A$ và $C$ là $B$ và $D$',
        'Chỉ có duy nhất đỉnh $B$ cách đều hai điểm $A$ và $C$'
    ]
    loigiai_nb_1 = ('Vì $ABCD$ là hình vuông cạnh $%s\\text{ cm}$ nên $BA = BC = %s\\text{ cm}$ và $DA = DC = %s\\text{ cm}$, do đó hai đỉnh $B$ và $D$ cách đều hai điểm $A$ và $C$.' % (a, a, a))

    list_th_da_1 = [
        '\\True Ngoài đỉnh $A$, đỉnh $C$ cách đều hai đường thẳng $AB$ và $AD$ với khoảng cách cùng bằng $%s\\text{ cm}$' % a,
        'Đỉnh $B$ và đỉnh $D$ cách đều hai đường thẳng $AB$ và $AD$ với khoảng cách cùng bằng $%s\\text{ cm}$' % a
    ]
    loigiai_th_1 = ('Khoảng cách từ $C$ đến $AB$ là $CB = %s\\text{ cm}$ và đến $AD$ là $CD = %s\\text{ cm}$ (còn $B \\in AB$ nên khoảng cách từ $B$ đến $AB$ bằng $0$). Vậy đỉnh $C$ cách đều hai đường thẳng $AB, AD$.' % (a, a))

    list_vd_da_1 = [
        '\\True Nếu $M$ nằm giữa $B$ và $C$ thì $AM$ luôn lớn hơn $%s\\text{ cm}$ và nhỏ hơn $AC$' % a,
        'Nếu $M$ nằm giữa $B$ và $C$ thì $AM$ luôn lớn hơn $AC$'
    ]
    loigiai_vd_1 = ('Khi $M$ nằm giữa $B$ và $C$, $AB = %s\\text{ cm}$ là đường vuông góc còn $AM$ là đường xiên nên $AM > %s\\text{ cm}$. Đồng thời $\\widehat{AMC}$ tù nên trong $\\Delta AMC$ có $AM < AC$.' % (a, a))

    list_vdc_da_1 = [
        '\\True Khi $M$ chạy trên các cạnh của hình vuông, $AM$ đạt giá trị lớn nhất khi $M$ trùng với đỉnh $C$',
        'Khi $M$ chạy trên các cạnh của hình vuông, $AM$ đạt giá trị lớn nhất khi $M$ trùng với đỉnh $B$'
    ]
    loigiai_vdc_1 = ('Nếu $M$ thuộc cạnh $AB$ hoặc $AD$ thì $AM \\le %s\\text{ cm} < AC$; nếu $M$ thuộc cạnh $BC$ hoặc $CD$ (khác $C$) thì $AM < AC$. Vậy $AM$ lớn nhất bằng $AC$ khi $M \\equiv C$.' % a)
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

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

def bt_dang2_p2_b2_c9_hh7(self):
    a = random.choice([4, 5, 6])
    b = a + random.choice([3, 4])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.6);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (4.2,2.6);\n'
        '\\coordinate (M) at (2.0,0);\n'
        '\\coordinate (N) at (4.2,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M) (A)--(C) (A)--(N);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Lấy điểm $M$ nằm giữa $B$ và $C$, điểm $N$ nằm giữa $C$ và $D$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (a, b, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $A$ đến đường thẳng $BC$ bằng $%s\\text{ cm}$' % a,
        'Khoảng cách từ điểm $A$ đến đường thẳng $BC$ bằng $%s\\text{ cm}$' % b
    ]
    loigiai_nb_1 = ('Vì $ABCD$ là hình chữ nhật nên $AB \\perp BC$ tại $B$, do đó khoảng cách từ $A$ đến đường thẳng $BC$ bằng $AB = %s\\text{ cm}$.' % a)

    list_th_da_1 = [
        '\\True $AB < AM < AC$',
        '$AM < AB < AC$'
    ]
    loigiai_th_1 = ('Từ $A$ đến đường thẳng $BC$, $AB$ là đường vuông góc còn $AM$ là đường xiên nên $AB < AM$. Trong $\\Delta ABM$ vuông tại $B$ có $\\widehat{AMB} < 90^{\\circ}$ nên góc kề bù $\\widehat{AMC} > 90^{\\circ}$, suy ra $AM < AC$. Vậy $AB < AM < AC$.')

    list_vd_da_1 = [
        '\\True Khoảng cách từ $C$ đến đường thẳng $AB$ lớn hơn khoảng cách từ $A$ đến đường thẳng $BC$',
        'Khoảng cách từ $C$ đến đường thẳng $AB$ nhỏ hơn khoảng cách từ $A$ đến đường thẳng $BC$'
    ]
    loigiai_vd_1 = ('Khoảng cách từ $C$ đến $AB$ là $CB = %s\\text{ cm}$, còn khoảng cách từ $A$ đến $BC$ là $AB = %s\\text{ cm}$. Vì $%s > %s$ nên khẳng định đúng.' % (b, a, b, a))

    list_vdc_da_1 = [
        '\\True Độ dài đoạn thẳng $AN$ nhỏ hơn độ dài đường chéo $AC$',
        'Độ dài đoạn thẳng $AN$ lớn hơn độ dài đường chéo $AC$'
    ]
    loigiai_vdc_1 = ('Vì $AD \\perp CD$ tại $D$ nên $AD < AN$, đồng thời trong $\\Delta ADN$ vuông tại $D$ có $\\widehat{AND} < 90^{\\circ} \\Rightarrow \\widehat{ANC} > 90^{\\circ}$. Trong $\\Delta ANC$ tù tại $N$, cạnh đối diện $AC$ lớn hơn $AN$, tức là $AN < AC$.')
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

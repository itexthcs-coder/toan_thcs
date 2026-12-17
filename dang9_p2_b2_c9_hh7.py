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

def bt_dang9_p2_b2_c9_hh7(self):
    ang_A = random.choice([105, 112, 120])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (A) at (1.5,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (B) at (0,2.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (H)--(A) (B)--(H);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có góc $\\widehat{BAC} = %s^{\\circ}$. Kẻ $BH \\perp AC$ tại $H$ ($H$ thuộc đường thẳng $AC$). Xét tính đúng sai của các khẳng định sau: %s' % (ang_A, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $B$ đến đường thẳng $AC$ bằng độ dài đoạn thẳng $BH$',
        'Vì $H$ không nằm trên đoạn $AC$ nên $BH$ không phải là khoảng cách từ $B$ đến đường thẳng $AC$'
    ]
    loigiai_nb_1 = ('Khoảng cách từ điểm $B$ đến đường thẳng $AC$ là độ dài đường vuông góc hạ từ $B$ xuống đường thẳng $AC$, do đó bằng $BH$ ngay cả khi $H$ nằm ngoài đoạn thẳng $AC$.')

    list_th_da_1 = [
        '\\True Điểm $H$ nằm trên tia đối của tia $AC$',
        'Điểm $H$ nằm giữa hai điểm $A$ và $C$'
    ]
    loigiai_th_1 = ('Vì $\\widehat{BAC} = %s^{\\circ} > 90^{\\circ}$ nên góc kề bù $\\widehat{BAH} = %s^{\\circ} < 90^{\\circ}$. Trong $\\Delta BHA$ vuông tại $H$, góc nhọn $\\widehat{BAH}$ nằm về phía tia đối của tia $AC$, nên $H$ nằm trên tia đối của tia $AC$.' % (ang_A, 180 - ang_A))

    list_vd_da_1 = [
        '\\True $BH < AB < BC$',
        '$AB < BH < BC$'
    ]
    loigiai_vd_1 = ('Trong $\\Delta BHA$ vuông tại $H$, $BH$ là đường vuông góc còn $BA$ là đường xiên nên $BH < AB$. Trong $\\Delta ABC$ tù tại $A$ nên $AB < BC$. Vậy $BH < AB < BC$.')

    list_vdc_da_1 = [
        '\\True $BH + AB < 2BC$',
        '$BH + AB > 2BC$'
    ]
    loigiai_vdc_1 = ('Vì $BH < AB < BC$ nên $BH < BC$ và $AB < BC$, cộng vế theo vế ta được $BH + AB < 2BC$.')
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

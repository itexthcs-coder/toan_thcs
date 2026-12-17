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

def bt_dang15_p2_b2_c9_hh7(self):
    h_val = random.choice([4, 5, 6])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (1.5,0);\n'
        '\\coordinate (M) at (2.6,0);\n'
        '\\coordinate (C) at (5.2,0);\n'
        '\\coordinate (A) at (1.5,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (1.75,0)--(1.75,0.25)--(1.5,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ nhọn có đường cao $AH = %s\\text{ cm}$ và đường trung tuyến $AM$ ($H, M$ thuộc cạnh $BC$). Biết điểm $H$ nằm giữa $B$ và $M$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (h_val, tikz))

    list_nb_da_1 = [
        '\\True Đường cao $AH$ ngắn hơn cả $AB$, $AM$ và $AC$',
        'Đường cao $AH$ chỉ ngắn hơn $AB$, có thể dài hơn $AM$'
    ]
    loigiai_nb_1 = ('Từ $A$ đến đường thẳng $BC$, $AH$ là đường vuông góc còn $AB, AM, AC$ đều là các đường xiên ($B, M, C \\neq H$), nên $AH$ ngắn hơn cả $AB, AM$ và $AC$.')

    list_th_da_1 = [
        '\\True $HB < HM < HC$',
        '$HC < HM < HB$'
    ]
    loigiai_th_1 = ('Vì $M$ là trung điểm của $BC$ nên $MB = MC$. Mà $H$ nằm giữa $B$ và $M$ nên $HB < MB$ và $HM = MB - HB > 0$, trong khi $HC = HM + MC = HM + MB > HM$. Suy ra $HB < HM < HC$.')

    list_vd_da_1 = [
        '\\True $AB < AM < AC$',
        '$AC < AM < AB$'
    ]
    loigiai_vd_1 = ('Trên tia $HC$, vì $HB < HM < HC$ nên $B$ nằm giữa $H$ và $M$, $M$ nằm giữa $H$ và $C$. Trong $\\Delta AHB$ vuông tại $H$, góc $\\widehat{ABH}$ nhọn suy ra góc kề bù $\\widehat{ABM}$ tù, nên trong $\\Delta ABM$ có $AB < AM$. Tương tự trong $\\Delta AHM$ vuông tại $H$, góc $\\widehat{AMH}$ nhọn suy ra góc kề bù $\\widehat{AMC}$ tù, nên trong $\\Delta AMC$ có $AM < AC$. Vậy $AB < AM < AC$.')

    list_vdc_da_1 = [
        '\\True $\\widehat{C} < \\widehat{B}$ và $AB + AC > %s\\text{ cm}$' % (2 * h_val),
        '$\\widehat{B} < \\widehat{C}$ và $AB + AC < %s\\text{ cm}$' % (2 * h_val)
    ]
    loigiai_vdc_1 = ('Vì $AB < AC$ nên theo định lí quan hệ góc và cạnh đối diện ta có $\\widehat{C} < \\widehat{B}$. Đồng thời $AB > AH = %s\\text{ cm}$ và $AC > AH = %s\\text{ cm}$ nên $AB + AC > %s\\text{ cm}$.' % (h_val, h_val, 2 * h_val))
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

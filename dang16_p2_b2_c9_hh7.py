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

def bt_dang16_p2_b2_c9_hh7(self):
    width_m = random.choice([15, 20, 25])
    v = random.choice([1, 2])
    t_min = Decimal(width_m) / Decimal(v)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,2.4);\n'
        '\\coordinate (R) at (4.6,2.4);\n'
        '\\coordinate (A) at (0.5,2.4);\n'
        '\\coordinate (B) at (2.2,2.4);\n'
        '\\coordinate (C) at (3.9,2.4);\n'
        '\\coordinate (O) at (0.5,0);\n'
        '\\draw[line width=1pt] (L)--(R) (-0.6,0)--(4.6,0) (O)--(A) (O)--(B) (O)--(C);\n'
        '\\draw[line width=1pt] (0.5,2.15)--(0.75,2.15)--(0.75,2.4);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Trong một bể bơi hình chữ nhật rộng $%s\\text{ m}$, bạn Nam đứng ở điểm $O$ tại một thành bể và chọn bơi sang thành bể đối diện dọc theo một trong ba đường thẳng $OA$, $OB$, $OC$ với cùng vận tốc $%s\\text{ m/s}$ (như hình vẽ). Biết $OA$ vuông góc với thành bể đối diện tại $A$, điểm $B$ nằm giữa $A$ và $C$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (width_m, v, tikz))

    list_nb_da_1 = [
        '\\True Đường bơi $OA$ là đường vuông góc còn $OB, OC$ là các đường xiên',
        'Ba đường bơi $OA, OB, OC$ đều là các đường xiên'
    ]
    loigiai_nb_1 = ('Vì $OA$ vuông góc với thành bể chứa $A, B, C$ tại $A$ nên $OA$ là đường vuông góc, còn $OB, OC$ ($B, C \\neq A$) là các đường xiên.')

    list_th_da_1 = [
        '\\True Để sang bờ bên kia nhanh nhất, bạn Nam nên chọn đường bơi $OA$',
        'Để sang bờ bên kia nhanh nhất, bạn Nam nên chọn đường bơi $OC$'
    ]
    loigiai_th_1 = ('Vì $OA$ là đường vuông góc nên $OA$ là đường ngắn nhất trong ba đường $OA, OB, OC$. Bơi với cùng vận tốc nên đi quãng đường ngắn nhất $OA$ sẽ mất ít thời gian nhất.')

    list_vd_da_1 = [
        '\\True Thời gian bơi theo đường $OB$ ít hơn thời gian bơi theo đường $OC$',
        'Thời gian bơi theo đường $OB$ nhiều hơn thời gian bơi theo đường $OC$'
    ]
    loigiai_vd_1 = ('Vì $B$ nằm giữa $A$ và $C$ nên góc $\\widehat{OBA}$ nhọn, suy ra góc kề bù $\\widehat{OBC}$ là góc tù. Trong $\\Delta OBC$ có $OB < OC$, nên thời gian bơi theo $OB$ ít hơn theo $OC$.')

    list_vdc_da_1 = [
        '\\True Nếu bơi theo đường $OB$ thì thời gian bơi lớn hơn $%s$ giây' % fmt_num(t_min),
        'Nếu bơi theo đường $OB$ thì thời gian bơi bằng đúng $%s$ giây' % fmt_num(t_min)
    ]
    loigiai_vdc_1 = ('Chiều rộng bể chính là khoảng cách $OA = %s\\text{ m}$, thời gian bơi theo $OA$ là $\\dfrac{%s}{%s} = %s$ giây. Vì $OB > OA$ nên thời gian bơi theo $OB$ lớn hơn $%s$ giây.' % (width_m, width_m, v, fmt_num(t_min), fmt_num(t_min)))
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

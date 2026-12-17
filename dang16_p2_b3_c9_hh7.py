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

def bt_dang16_p2_b3_c9_hh7(self):
    ab_dist = random.choice([120, 150, 180])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,0);\n'
        '\\coordinate (R) at (4.8,0);\n'
        '\\coordinate (A) at (0.6,2.2);\n'
        '\\coordinate (B) at (3.8,-1.2);\n'
        '\\coordinate (C) at (2.67,0);\n'
        '\\coordinate (C1) at (0.8,0);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(C1)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (C1) circle (1pt) node[below left] {$C\'$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một trạm biến áp $A$ và một khu dân cư $B$ ở hai bên một con sông có bờ phía khu dân cư coi là đường thẳng $d$, biết khoảng cách đường thẳng $AB = %s\\text{ m}$ cắt $d$ tại điểm $C$. So sánh phương án dựng cột điện tại $C$ với phương án dựng cột điện tại một điểm $C\' \\in d$ ($C\' \\neq C$). Xét tính đúng sai của các khẳng định sau: %s' % (ab_dist, tikz))

    list_nb_da_1 = [
        '\\True Nếu dựng cột điện tại $C$ (nằm giữa $A$ và $B$) thì tổng độ dài dây dẫn $CA + CB = %s\\text{ m}$' % ab_dist,
        'Nếu dựng cột điện tại $C$ thì tổng độ dài dây dẫn $CA + CB$ nhỏ hơn $%s\\text{ m}$' % ab_dist
    ]
    loigiai_nb_1 = ('Vì $C$ nằm trên đoạn thẳng $AB$ nên $CA + CB = AB = %s\\text{ m}$.' % ab_dist)

    list_th_da_1 = [
        '\\True Nếu dựng cột tại $C\' \\neq C$ thì $A, B, C\'$ tạo thành một tam giác và $C\'A + C\'B > %s\\text{ m}$' % ab_dist,
        'Nếu dựng cột tại $C\' \\neq C$ thì $C\'A + C\'B = %s\\text{ m}$' % ab_dist
    ]
    loigiai_th_1 = ('Vì $C\'$ không nằm trên đường thẳng $AB$ nên ba điểm $A, B, C\'$ không thẳng hàng và lập thành $\\Delta AC\'B$. Theo bất đẳng thức tam giác, $C\'A + C\'B > AB = %s\\text{ m}$.' % ab_dist)

    list_vd_da_1 = [
        '\\True Dựng cột điện tại $C$ cho tổng độ dài dây dẫn điện cần dùng là ngắn nhất',
        'Dựng cột điện càng xa $C$ thì tổng độ dài dây dẫn điện càng ngắn'
    ]
    loigiai_vd_1 = ('Với mọi $C\' \\neq C$ trên $d$, $C\'A + C\'B > AB = CA + CB$, nên dựng cột tại $C$ tiết kiệm dây nhất.')

    list_vdc_da_1 = [
        '\\True Nếu mua đúng $%s\\text{ m}$ dây dẫn thì chỉ có thể nối thẳng qua vị trí $C$, không đủ nối qua $C\'$' % ab_dist,
        'Với $%s\\text{ m}$ dây dẫn, ta vẫn có thể nối dây đi qua điểm $C\'$' % ab_dist
    ]
    loigiai_vdc_1 = ('Vì $C\'A + C\'B > %s\\text{ m}$ nên cuộn dây $%s\\text{ m}$ chỉ vừa đủ khi đi qua $C$, không thể kéo qua $C\'$.' % (ab_dist, ab_dist))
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

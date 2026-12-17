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

def bt_dang6_p2_b3_c9_hh7(self):
    P = random.choice([18, 22, 26, 30])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.5,2.8);\n'
        '\\coordinate (D) at (2.4,0);\n'
        '\\coordinate (E) at (2.9,1.5);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (B)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$. Lấy điểm $D$ nằm giữa $B$ và $C$, điểm $E$ nằm giữa $A$ và $C$. Xét tính đúng sai của các khẳng định sau: %s' % (P, tikz))

    list_nb_da_1 = [
        '\\True Trong $\\Delta ABD$ và $\\Delta ACD$, ta có $AD < AB + BD$ và $AD < AC + CD$',
        'Trong $\\Delta ABD$, ta có $AD > AB + BD$'
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABD$ và $\\Delta ACD$, ta luôn có $AD < AB + BD$ và $AD < AC + CD$.')

    list_th_da_1 = [
        '\\True Độ dài đoạn thẳng $AD$ luôn nhỏ hơn $%s\\text{ cm}$' % half_P,
        'Độ dài đoạn thẳng $AD$ có thể bằng $%s\\text{ cm}$' % half_P
    ]
    loigiai_th_1 = ('Cộng $AD < AB + BD$ và $AD < AC + CD$ ta được $2AD < AB + AC + (BD + CD) = %s\\text{ cm} \\Rightarrow AD < %s\\text{ cm}$.' % (P, half_P))

    list_vd_da_1 = [
        '\\True Nếu $AD$ là số nguyên (theo $\\text{cm}$) thì giá trị lớn nhất của $AD$ là $%s\\text{ cm}$' % (half_P - 1),
        'Nếu $AD$ là số nguyên thì $AD$ lớn nhất là $%s\\text{ cm}$' % half_P
    ]
    loigiai_vd_1 = ('Vì $AD < %s$ và $AD \\in \\mathbb{Z}$ nên $AD_{\\max} = %s\\text{ cm}$.' % (half_P, half_P - 1))

    list_vdc_da_1 = [
        '\\True Tổng độ dài $AD + BE$ luôn nhỏ hơn chu vi $%s\\text{ cm}$ của $\\Delta ABC$' % P,
        'Tổng độ dài $AD + BE$ luôn lớn hơn $%s\\text{ cm}$' % P
    ]
    loigiai_vdc_1 = ('Tương tự ta cũng có $BE < \\dfrac{AB + BC + AC}{2} = %s\\text{ cm}$. Cộng với $AD < %s\\text{ cm}$ suy ra $AD + BE < %s\\text{ cm}$.' % (half_P, half_P, P))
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

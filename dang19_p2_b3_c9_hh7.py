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

def bt_dang19_p2_b3_c9_hh7(self):
    P = random.choice([36, 40, 48])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.7,2.7);\n'
        '\\coordinate (D) at (2.5,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một khu vườn hình $\\Delta ABC$ có tổng chiều dài hàng rào ba cạnh (chu vi) bằng $%s\\text{ m}$. Chủ vườn làm một lối đi thẳng từ cổng $A$ đến một vị trí $D$ nằm giữa hàng rào $BC$. Xét tính đúng sai của các khẳng định sau: %s' % (P, tikz))

    list_nb_da_1 = [
        '\\True Chiều dài lối đi $AD$ luôn nhỏ hơn $AB + BD$ và nhỏ hơn $AC + CD$',
        'Chiều dài lối đi $AD$ có thể lớn hơn $AB + BD$'
    ]
    loigiai_nb_1 = ('Theo bất đẳng thức tam giác cho $\\Delta ABD$ và $\\Delta ACD$, ta luôn có $AD < AB + BD$ và $AD < AC + CD$.')

    list_th_da_1 = [
        '\\True Chiều dài lối đi $AD$ luôn nhỏ hơn $%s\\text{ m}$' % half_P,
        'Chiều dài lối đi $AD$ có thể lớn hơn $%s\\text{ m}$' % half_P
    ]
    loigiai_th_1 = ('Cộng $AD < AB + BD$ và $AD < AC + CD$ được $2AD < AB + AC + BC = %s\\text{ m} \\Rightarrow AD < %s\\text{ m}$.' % (P, half_P))

    list_vd_da_1 = [
        '\\True Độ dài mỗi cạnh hàng rào $AB, BC, CA$ đều nhỏ hơn $%s\\text{ m}$' % half_P,
        'Một cạnh hàng rào của khu vườn có thể dài bằng $%s\\text{ m}$' % half_P
    ]
    loigiai_vd_1 = ('Vì mỗi cạnh nhỏ hơn tổng hai cạnh còn lại, nên hai lần mỗi cạnh nhỏ hơn chu vi $%s\\text{ m}$, tức mỗi cạnh đều nhỏ hơn $%s\\text{ m}$.' % (P, half_P))

    list_vdc_da_1 = [
        '\\True Với cuộn dây tưới dài đúng $%s\\text{ m}$, chủ vườn luôn kéo thẳng đủ từ $A$ đến bất kì điểm $D$ nào giữa $B$ và $C$' % half_P,
        'Với cuộn dây dài $%s\\text{ m}$, có vị trí $D$ nằm giữa $B$ và $C$ mà dây không kéo tới được' % half_P
    ]
    loigiai_vdc_1 = ('Do $AD < %s\\text{ m}$ với mọi điểm $D$ nằm giữa $B$ và $C$ nên cuộn dây dài $%s\\text{ m}$ luôn dài hơn đoạn $AD$.' % (half_P, half_P))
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

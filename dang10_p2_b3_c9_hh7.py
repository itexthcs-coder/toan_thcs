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

def bt_dang10_p2_b3_c9_hh7(self):
    P = random.choice([16, 20, 24])
    half_P = P // 2
    cnt_int = (P - 1) - (half_P + 1) + 1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.7,2.8);\n'
        '\\coordinate (M) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(A) (M)--(B) (M)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$ và điểm $M$ nằm bên trong $\\Delta ABC$. Xét tính đúng sai của các khẳng định sau: %s' % (P, tikz))

    list_nb_da_1 = [
        '\\True $MA + MB > AB$, $MB + MC > BC$ và $MC + MA > CA$',
        '$MA + MB < AB$ với mọi điểm $M$ nằm trong tam giác'
    ]
    loigiai_nb_1 = ('Áp dụng trực tiếp bất đẳng thức tam giác cho ba tam giác $MAB, MBC, MCA$, mỗi tổng hai cạnh đều lớn hơn cạnh còn lại.')

    list_th_da_1 = [
        '\\True $MA + MB + MC > %s\\text{ cm}$' % half_P,
        '$MA + MB + MC < %s\\text{ cm}$' % half_P
    ]
    loigiai_th_1 = ('Cộng ba bất đẳng thức $MA + MB > AB$, $MB + MC > BC$, $MC + MA > CA$ được $2(MA + MB + MC) > %s \\Rightarrow MA + MB + MC > %s\\text{ cm}$.' % (P, half_P))

    list_vd_da_1 = [
        '\\True Tổng $MA + MB + MC$ luôn nhỏ hơn $%s\\text{ cm}$' % P,
        'Tổng $MA + MB + MC$ có thể lớn hơn $%s\\text{ cm}$' % P
    ]
    loigiai_vd_1 = ('Theo kết quả Bài 9.12 SGK ($MA + MB < CA + CB$), cộng cả ba bất đẳng thức tương tự rồi chia cho $2$ ta thu được $MA + MB + MC < AB + BC + CA = %s\\text{ cm}$.' % P)

    list_vdc_da_1 = [
        '\\True Nếu $MA + MB + MC$ là số nguyên (theo $\\text{cm}$) thì giá trị đó thuộc khoảng từ $%s$ đến $%s$ (gồm $%s$ giá trị nguyên)' % (half_P + 1, P - 1, cnt_int),
        'Nếu $MA + MB + MC$ là số nguyên thì có đúng $1$ giá trị thỏa mãn'
    ]
    loigiai_vdc_1 = ('Từ $%s < MA + MB + MC < %s$, các giá trị nguyên nằm trong tập $\\{%s; \\dots; %s\\}$ gồm $%s$ giá trị.' % (half_P, P, half_P + 1, P - 1, cnt_int))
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

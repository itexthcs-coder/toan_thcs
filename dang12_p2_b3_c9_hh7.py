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

def bt_dang12_p2_b3_c9_hh7(self):
    P = random.choice([16, 20, 24])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.6,2.8);\n'
        '\\coordinate (M) at (0.8,1.4);\n'
        '\\coordinate (N) at (3.0,1.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
        '\\draw[line width=1pt, dashed] (M)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$. Lấy điểm $M$ nằm giữa $A$ và $B$, điểm $N$ nằm giữa $A$ và $C$. Xét tính đúng sai của các khẳng định sau: %s' % (P, tikz))

    list_nb_da_1 = [
        '\\True Trong $\\Delta AMN$, ta có $MN < AM + AN$',
        'Trong $\\Delta AMN$, ta có $MN > AM + AN$'
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta AMN$, độ dài cạnh $MN$ nhỏ hơn tổng $AM + AN$.')

    list_th_da_1 = [
        '\\True Nối $M$ với $C$, ta có $MN < MC + CN$ và $MC < MB + BC$, suy ra $MN < MB + BC + CN$',
        'Nối $M$ với $C$, ta có $MN > MC + CN$'
    ]
    loigiai_th_1 = ('Trong $\\Delta MNC$ có $MN < MC + CN$; trong $\\Delta MBC$ có $MC < MB + BC$. Do đó $MN < MB + BC + CN$.')

    list_vd_da_1 = [
        '\\True Độ dài đoạn thẳng $MN$ luôn nhỏ hơn $%s\\text{ cm}$' % half_P,
        'Độ dài đoạn thẳng $MN$ có thể bằng $%s\\text{ cm}$' % half_P
    ]
    loigiai_vd_1 = ('Cộng $MN < AM + AN$ và $MN < MB + BC + CN$, ta được $2MN < (AM + MB) + (AN + CN) + BC = %s\\text{ cm} \\Rightarrow MN < %s\\text{ cm}$.' % (P, half_P))

    list_vdc_da_1 = [
        '\\True Nếu độ dài $MN$ (tính theo $\\text{cm}$) là một số nguyên thì $MN$ lớn nhất bằng $%s\\text{ cm}$' % (half_P - 1),
        'Có thể chọn $M, N$ sao cho độ dài $MN$ bằng $%s\\text{ cm}$' % (half_P + 1)
    ]
    loigiai_vdc_1 = ('Vì $MN < %s\\text{ cm}$ nên nếu $MN$ là số nguyên thì $MN \\le %s\\text{ cm}$, không thể bằng $%s\\text{ cm}$.' % (half_P, half_P - 1, half_P + 1))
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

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

def bt_dang8_p2_b4_c9_hh7(self):
    ang_A = random.choice([52, 64, 72])
    bc_ang = (180 - ang_A) // 2
    half_bc_ang = bc_ang // 2
    bic = 180 - 2 * half_bc_ang

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (M) at (2.0,0);\n'
        '\\coordinate (A) at (2.0,3.2);\n'
        '\\coordinate (E) at (2.82,1.89);\n'
        '\\coordinate (F) at (1.18,1.89);\n'
        '\\coordinate (I) at (2.0,1.18);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(E) (C)--(F) (A)--(M);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\fill (F) circle (1pt) node[above left] {$F$};\n'
        '\\fill (I) circle (1pt) node[above right] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$ có $\\widehat{A} = %s^{\\circ}$. Gọi $BE$ ($E \\in AC$) và $CF$ ($F \\in AB$) là hai đường phân giác cắt nhau tại $I$, còn $AM$ là đường trung tuyến xuất phát từ $A$ ($M \\in BC$). Xét tính đúng sai của các khẳng định sau: %s' % (ang_A, tikz))

    list_nb_da_1 = [
        '\\True $\\Delta BEC = \\Delta CFB$ (góc - cạnh - góc), suy ra $BE = CF$',
        'Độ dài hai đường phân giác $BE$ và $CF$ không bằng nhau'
    ]
    loigiai_nb_1 = ('Vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{ABC} = \\widehat{ACB} = %s^{\\circ}$, suy ra $\\widehat{EBC} = \\widehat{FCB} = %s^{\\circ}$. Xét $\\Delta BEC$ và $\\Delta CFB$ có $\\widehat{EBC} = \\widehat{FCB}$, $BC$ chung, $\\widehat{ECB} = \\widehat{FBC}$, suy ra $\\Delta BEC = \\Delta CFB$ (g.c.g) $\\Rightarrow BE = CF$.' % (bc_ang, half_bc_ang))

    list_th_da_1 = [
        '\\True Điểm $I$ nằm trên đường trung tuyến $AM$ của $\\Delta ABC$',
        'Điểm $I$ không nằm trên đường trung tuyến $AM$'
    ]
    loigiai_th_1 = ('Theo Ví dụ 2 SGK, trong tam giác cân tại $A$, giao điểm $I$ của ba đường phân giác nằm trên đường phân giác xuất phát từ $A$, mà đường phân giác này đồng thời là đường trung tuyến $AM$.')

    list_vd_da_1 = [
        '\\True $\\Delta IBC$ là tam giác cân tại $I$ và $\\widehat{BIC} = %s^{\\circ}$' % bic,
        '$\\widehat{BIC} = %s^{\\circ}$' % (180 - ang_A)
    ]
    loigiai_vd_1 = ('Vì $\\widehat{IBC} = \\widehat{ICB} = %s^{\\circ}$ nên $\\Delta IBC$ cân tại $I$ và $\\widehat{BIC} = 180^{\\circ} - 2 \\cdot %s^{\\circ} = %s^{\\circ}$.' % (half_bc_ang, half_bc_ang, bic))

    list_vdc_da_1 = [
        '\\True $IE = IF$ và $AM \\perp BC$ tại $M$',
        '$IE$ lớn hơn $IF$'
    ]
    loigiai_vdc_1 = ('Vì $IB = IC$ và $BE = CF$ nên $IE = BE - IB = CF - IC = IF$. Đồng thời $\\Delta ABM = \\Delta ACM$ (c.c.c) $\\Rightarrow \\widehat{AMB} = \\widehat{AMC} = 90^{\\circ}$, tức $AM \\perp BC$.')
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

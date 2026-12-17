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

def bt_dang5_p2_b3_c9_hh7(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.4,0);\n'
        '\\coordinate (C) at (1.3,2.8);\n'
        '\\coordinate (M) at (1.7,0.7);\n'
        '\\coordinate (N) at (2.87,1.38);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(N) (M)--(B);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho điểm $M$ nằm bên trong $\\Delta ABC$, gọi $N$ là giao điểm của tia $AM$ với cạnh $BC$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau: %s' % tikz)

    list_nb_da_1 = [
        '\\True Trong $\\Delta MNB$, ta có $MB < MN + NB$, suy ra $MA + MB < NA + NB$',
        'Trong $\\Delta MNB$, ta có $MB > MN + NB$'
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta MNB$: $MB < MN + NB$. Cộng $MA$ vào hai vế và dùng $MA + MN = NA$ (do $M$ nằm giữa $A, N$), ta được $MA + MB < NA + NB$.')

    list_th_da_1 = [
        '\\True Trong $\\Delta ANC$, ta có $NA < CA + CN$, suy ra $NA + NB < CA + CB$',
        'Trong $\\Delta ANC$, ta có $NA > CA + CN$'
    ]
    loigiai_th_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ANC$: $NA < CA + CN$. Cộng $NB$ vào hai vế và dùng $CN + NB = CB$ (do $N$ nằm giữa $B, C$), ta được $NA + NB < CA + CB$.')

    list_vd_da_1 = [
        '\\True $MA + MB < CA + CB$',
        '$MA + MB > CA + CB$'
    ]
    loigiai_vd_1 = ('Từ $MA + MB < NA + NB$ và $NA + NB < CA + CB$, suy ra $MA + MB < CA + CB$.')

    list_vdc_da_1 = [
        '\\True Chứng minh tương tự cho $MB + MC$ và $MC + MA$, suy ra $MA + MB + MC < AB + BC + CA$',
        'Tổng $MA + MB + MC$ có thể lớn hơn chu vi $\\Delta ABC$'
    ]
    loigiai_vdc_1 = ('Tương tự ta có $MA + MB < CA + CB$, $MB + MC < AB + AC$, $MC + MA < BC + BA$. Cộng vế theo vế rồi chia cho $2$ suy ra $MA + MB + MC < AB + BC + CA$.')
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

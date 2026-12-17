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

def bt_dang8_p2_b3_c9_hh7(self):
    P = random.choice([24, 28, 32, 36])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.2,0.3);\n'
        '\\coordinate (C) at (3.4,2.8);\n'
        '\\coordinate (D) at (0.6,2.4);\n'
        '\\coordinate (O) at (1.92,1.38);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (O) circle (1pt) node[above] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho tứ giác $ABCD$ (như hình vẽ) có chu vi bằng $%s\\text{ cm}$, hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Xét tính đúng sai của các khẳng định sau: %s' % (P, tikz))

    list_nb_da_1 = [
        '\\True Đường chéo $AC$ nhỏ hơn $AB + BC$ và nhỏ hơn $AD + DC$',
        'Đường chéo $AC$ lớn hơn $AB + BC$'
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$ và $\\Delta ADC$, ta có $AC < AB + BC$ và $AC < AD + DC$.')

    list_th_da_1 = [
        '\\True Độ dài mỗi đường chéo $AC, BD$ đều nhỏ hơn $%s\\text{ cm}$' % half_P,
        'Độ dài đường chéo $AC$ có thể bằng $%s\\text{ cm}$' % half_P
    ]
    loigiai_th_1 = ('Cộng $AC < AB + BC$ và $AC < AD + DC$ được $2AC < AB + BC + CD + DA = %s\\text{ cm} \\Rightarrow AC < %s\\text{ cm}$. Tương tự $BD < %s\\text{ cm}$.' % (P, half_P, half_P))

    list_vd_da_1 = [
        '\\True Tổng độ dài hai đường chéo $AC + BD$ luôn nhỏ hơn $%s\\text{ cm}$' % P,
        'Tổng độ dài hai đường chéo $AC + BD$ có thể bằng $%s\\text{ cm}$' % P
    ]
    loigiai_vd_1 = ('Từ $AC < %s\\text{ cm}$ và $BD < %s\\text{ cm}$, cộng vế theo vế suy ra $AC + BD < %s\\text{ cm}$.' % (half_P, half_P, P))

    list_vdc_da_1 = [
        '\\True Tổng độ dài hai đường chéo $AC + BD$ luôn lớn hơn $%s\\text{ cm}$' % half_P,
        'Tổng độ dài hai đường chéo $AC + BD$ luôn nhỏ hơn $%s\\text{ cm}$' % half_P
    ]
    loigiai_vdc_1 = ('Áp dụng bất đẳng thức tam giác cho bốn tam giác $OAB, OBC, OCD, ODA$: $OA + OB > AB$, $OB + OC > BC$, $OC + OD > CD$, $OD + OA > DA$. Cộng cả bốn vế lại được $2(AC + BD) > %s\\text{ cm} \\Rightarrow AC + BD > %s\\text{ cm}$.' % (P, half_P))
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

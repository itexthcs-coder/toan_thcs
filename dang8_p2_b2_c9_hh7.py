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

def bt_dang8_p2_b2_c9_hh7(self):
    bc = random.choice([10, 12, 14])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.8,0);\n'
        '\\coordinate (A) at (1.7,3.1);\n'
        '\\coordinate (D) at (3.24,1.56);\n'
        '\\coordinate (E) at (0.86,1.57);\n'
        '\\coordinate (H) at (1.7,0.88);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (C)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho tam giác nhọn $ABC$ có cạnh $BC = %s\\text{ cm}$. Kẻ hai đường cao $BD$ ($D \\in AC$) và $CE$ ($E \\in AB$) cắt nhau tại điểm $H$ (nằm bên trong $\\Delta ABC$). Xét tính đúng sai của các khẳng định sau: %s' % (bc, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $B$ đến đường thẳng $AC$ bằng độ dài đường cao $BD$',
        'Khoảng cách từ điểm $B$ đến đường thẳng $AC$ bằng độ dài cạnh $AB$'
    ]
    loigiai_nb_1 = ('Vì $BD \\perp AC$ tại $D$ nên khoảng cách từ $B$ đến đường thẳng $AC$ bằng độ dài đoạn $BD$.')

    list_th_da_1 = [
        '\\True $BD < %s\\text{ cm}$ và $CE < %s\\text{ cm}$' % (bc, bc),
        'Có thể xảy ra $BD > %s\\text{ cm}$' % bc
    ]
    loigiai_th_1 = ('Trong $\\Delta BDC$ vuông tại $D$, $BD$ là đường vuông góc còn $BC$ là đường xiên nên $BD < BC = %s\\text{ cm}$. Tương tự trong $\\Delta CEB$ vuông tại $E$ có $CE < BC = %s\\text{ cm}$.' % (bc, bc))

    list_vd_da_1 = [
        '\\True Tổng độ dài hai đường cao $BD + CE$ nhỏ hơn $AB + AC$',
        'Tổng độ dài hai đường cao $BD + CE$ lớn hơn $AB + AC$'
    ]
    loigiai_vd_1 = ('Trong $\\Delta ABD$ vuông tại $D$ ta có $BD < AB$; trong $\\Delta ACE$ vuông tại $E$ ta có $CE < AC$. Cộng vế theo vế suy ra $BD + CE < AB + AC$.')

    list_vdc_da_1 = [
        '\\True Tổng khoảng cách từ $H$ đến hai đường thẳng $AC$ và $AB$ nhỏ hơn $HC + HB$',
        'Tổng khoảng cách từ $H$ đến hai đường thẳng $AC$ và $AB$ lớn hơn $HC + HB$'
    ]
    loigiai_vdc_1 = ('Khoảng cách từ $H$ đến $AC$ là $HD$ và đến $AB$ là $HE$. Trong $\\Delta HDC$ vuông tại $D$ có $HD < HC$; trong $\\Delta HEB$ vuông tại $E$ có $HE < HB$. Cộng vế theo vế suy ra $HD + HE < HC + HB$.')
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

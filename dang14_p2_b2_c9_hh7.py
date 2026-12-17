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

def bt_dang14_p2_b2_c9_hh7(self):
    ab = random.choice([4, 5, 6])
    ad = random.choice([3, 4])
    cd = ab + random.choice([3, 4])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (H) at (2.8,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (2.8,2.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(H);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25) (2.8,0.25)--(3.05,0.25)--(3.05,0);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^{\\circ}$) có $AB = %s\\text{ cm}$, $AD = %s\\text{ cm}$ và $CD = %s\\text{ cm}$. Kẻ $BH \\perp CD$ tại $H$ (biết $H$ nằm giữa $D$ và $C$ với $DH = AB = %s\\text{ cm}$ và $BH = AD = %s\\text{ cm}$). Xét tính đúng sai của các khẳng định sau: %s'
                     % (ab, ad, cd, ab, ad, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $B$ đến đường thẳng $AD$ bằng $%s\\text{ cm}$' % ab,
        'Khoảng cách từ điểm $B$ đến đường thẳng $AD$ bằng $%s\\text{ cm}$' % ad
    ]
    loigiai_nb_1 = ('Vì $\\widehat{A} = 90^{\\circ}$ nên $BA \\perp AD$ tại $A$, do đó khoảng cách từ $B$ đến $AD$ bằng $AB = %s\\text{ cm}$.' % ab)

    list_th_da_1 = [
        '\\True Khoảng cách từ điểm $B$ đến đường thẳng $CD$ bằng $%s\\text{ cm}$' % ad,
        'Khoảng cách từ điểm $B$ đến đường thẳng $CD$ bằng $%s\\text{ cm}$' % ab
    ]
    loigiai_th_1 = ('Vì $BH \\perp CD$ tại $H$ nên khoảng cách từ $B$ đến đường thẳng $CD$ bằng $BH = AD = %s\\text{ cm}$.' % ad)

    list_vd_da_1 = [
        '\\True Cạnh bên $BC$ dài hơn cạnh bên $AD$',
        'Cạnh bên $BC$ ngắn hơn cạnh bên $AD$'
    ]
    loigiai_vd_1 = ('Vì $DH = %s\\text{ cm} < %s\\text{ cm} = CD$ nên $H \\neq C$, do đó $BC$ là đường xiên còn $BH$ là đường vuông góc hạ từ $B$ xuống $CD$. Suy ra $BC > BH = AD$.' % (ab, cd))

    list_vdc_da_1 = [
        '\\True Lấy điểm $M$ bất kì nằm trên cạnh $CD$ ($M \\neq H$), ta luôn có $BM > %s\\text{ cm}$ và độ dài đoạn $HC = %s\\text{ cm}$' % (ad, cd - ab),
        'Lấy điểm $M$ bất kì nằm trên cạnh $CD$, độ dài $BM$ nhỏ hơn $%s\\text{ cm}$' % ad
    ]
    loigiai_vdc_1 = ('Với $M \\in CD$ ($M \\neq H$), $BM$ là đường xiên còn $BH = %s\\text{ cm}$ là đường vuông góc nên $BM > %s\\text{ cm}$. Ngoài ra $HC = CD - DH = %s - %s = %s\\text{ cm}$.' % (ad, ad, cd, ab, cd - ab))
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

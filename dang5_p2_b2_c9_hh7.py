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

def bt_dang5_p2_b2_c9_hh7(self):
    a = random.choice([6, 8, 10])
    h = a - random.choice([2, 3])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (2.0,0);\n'
        '\\coordinate (M) at (1.2,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (N) at (5.4,0);\n'
        '\\coordinate (A) at (2.0,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(N) (A)--(C) (A)--(H) (A)--(M) (A)--(N);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (N) circle (1pt) node[below right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho tam giác cân $ABC$ ($AB = AC = %s\\text{ cm}$) có đường cao $AH = %s\\text{ cm}$ ($H$ nằm giữa $B$ và $C$). Lấy điểm $M$ nằm giữa $B$ và $C$, và lấy điểm $N$ nằm trên tia đối của tia $CB$ ($N \\neq C$). Xét tính đúng sai của các khẳng định sau: %s'
                     % (a, h, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ đỉnh $A$ đến đường thẳng $BC$ bằng $%s\\text{ cm}$' % h,
        'Khoảng cách từ đỉnh $A$ đến đường thẳng $BC$ bằng $%s\\text{ cm}$' % a
    ]
    loigiai_nb_1 = ('Vì $AH \\perp BC$ tại $H$ nên khoảng cách từ điểm $A$ đến đường thẳng $BC$ bằng $AH = %s\\text{ cm}$.' % h)

    list_th_da_1 = [
        '\\True Khi $M$ di động giữa $B$ và $C$, độ dài $AM$ nhỏ nhất bằng $%s\\text{ cm}$ tại $M \\equiv H$' % h,
        'Khi $M$ di động giữa $B$ và $C$, độ dài $AM$ luôn nhỏ hơn $%s\\text{ cm}$' % h
    ]
    loigiai_th_1 = ('Nếu $M \\equiv H$ thì $AM = AH = %s\\text{ cm}$; nếu $M \\neq H$ thì $AM$ là đường xiên nên $AM > AH = %s\\text{ cm}$. Do đó giá trị nhỏ nhất của $AM$ là $%s\\text{ cm}$ khi $M \\equiv H$.' % (h, h, h))

    list_vd_da_1 = [
        '\\True Với mọi điểm $M$ nằm giữa $B$ và $C$, ta luôn có $AM < %s\\text{ cm}$' % a,
        'Tồn tại vị trí $M$ nằm giữa $B$ và $C$ sao cho $AM > %s\\text{ cm}$' % a
    ]
    loigiai_vd_1 = ('Nếu $M \\equiv H$ thì $AM = AH < AB = %s\\text{ cm}$. Nếu $M \\neq H$, một trong hai góc $\\widehat{AMB}, \\widehat{AMC}$ tù (chẳng hạn nếu $M$ nằm giữa $B, H$ thì $\\widehat{AMB}$ tù), suy ra $AM < AB = %s\\text{ cm}$.' % (a, a))

    list_vdc_da_1 = [
        '\\True Độ dài đoạn thẳng $AN$ luôn lớn hơn $%s\\text{ cm}$' % a,
        'Độ dài đoạn thẳng $AN$ có thể nhỏ hơn $%s\\text{ cm}$' % a
    ]
    loigiai_vdc_1 = ('Vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{ACB}$ là góc nhọn, suy ra góc kề bù $\\widehat{ACN}$ là góc tù. Trong $\\Delta ACN$ tù tại $C$, cạnh $AN$ đối diện góc tù là cạnh lớn nhất nên $AN > AC = %s\\text{ cm}$.' % a)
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

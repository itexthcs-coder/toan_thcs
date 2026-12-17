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

def bt_dang13_p2_b2_c9_hh7(self):
    ang_xOy = random.choice([56, 64, 72, 80])
    half_ang = ang_xOy // 2
    ma = random.choice([4, 5, Decimal('4.5')])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (X) at (4.5,0);\n'
        '\\coordinate (Y) at (2.8,3.6);\n'
        '\\coordinate (M) at (2.8,1.2);\n'
        '\\coordinate (A) at (2.8,0);\n'
        '\\coordinate (B) at (1.96,2.52);\n'
        '\\coordinate (C) at (3.9,0);\n'
        '\\draw[line width=1pt] (O)--(X) (O)--(Y) (O)--(M) (M)--(A) (M)--(B);\n'
        '\\draw[line width=1pt, dashed] (M)--(C);\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (M) circle (1pt) node[right] {$M$};\n'
        '\\node[below right] at (X) {$x$};\n'
        '\\node[above] at (Y) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho góc $\\widehat{xOy} = %s^{\\circ}$. Lấy điểm $M$ nằm trên tia phân giác của $\\widehat{xOy}$ ($M \\neq O$). Kẻ $MA \\perp Ox$ tại $A$ và $MB \\perp Oy$ tại $B$, biết $MA = %s\\text{ cm}$. Lấy thêm điểm $C \\in Ox$ ($C \\neq A$). Xét tính đúng sai của các khẳng định sau: %s'
                     % (ang_xOy, fmt_num(ma), tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $M$ đến đường thẳng $Ox$ bằng $%s\\text{ cm}$' % fmt_num(ma),
        'Khoảng cách từ điểm $M$ đến đường thẳng $Ox$ bằng độ dài đoạn $OM$'
    ]
    loigiai_nb_1 = ('Vì $MA \\perp Ox$ tại $A$ nên khoảng cách từ điểm $M$ đến đường thẳng $Ox$ bằng $MA = %s\\text{ cm}$.' % fmt_num(ma))

    list_th_da_1 = [
        '\\True $\\Delta OMA = \\Delta OMB$ (cạnh huyền - góc nhọn), suy ra $MB = %s\\text{ cm}$' % fmt_num(ma),
        'Khoảng cách từ $M$ đến $Oy$ lớn hơn $%s\\text{ cm}$' % fmt_num(ma)
    ]
    loigiai_th_1 = ('Hai tam giác vuông $\\Delta OMA$ (vuông tại $A$) và $\\Delta OMB$ (vuông tại $B$) có $OM$ chung và $\\widehat{MOA} = \\widehat{MOB} = %s^{\\circ}$, suy ra $\\Delta OMA = \\Delta OMB$ (ch-gn), do đó $MB = MA = %s\\text{ cm}$.' % (half_ang, fmt_num(ma)))

    list_vd_da_1 = [
        '\\True Độ dài đoạn thẳng $OM$ lớn hơn $%s\\text{ cm}$' % fmt_num(ma),
        'Độ dài đoạn thẳng $OM$ nhỏ hơn $%s\\text{ cm}$' % fmt_num(ma)
    ]
    loigiai_vd_1 = ('Trong $\\Delta OMA$ vuông tại $A$, cạnh huyền $OM$ đối diện góc vuông nên $OM > MA = %s\\text{ cm}$.' % fmt_num(ma))

    list_vdc_da_1 = [
        '\\True Đoạn thẳng $MC$ luôn dài hơn $MB$',
        'Có thể chọn điểm $C \\in Ox$ ($C \\neq A$) để $MC < MB$'
    ]
    loigiai_vdc_1 = ('Vì $MA$ là đường vuông góc còn $MC$ là đường xiên kẻ từ $M$ đến $Ox$ ($C \\neq A$) nên $MC > MA$. Mà $MA = MB$ nên $MC > MB$.')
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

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

def bt_dang1_p2_b2_c9_hh7(self):
    h = random.choice([Decimal('3.6'), Decimal('4.5'), Decimal('5.2')])
    m = h + Decimal('1.4')
    n = m + Decimal('1.9')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.8,0);\n'
        '\\coordinate (R) at (4.5,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (1.7,0);\n'
        '\\coordinate (N) at (3.6,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(H) (A)--(M) (A)--(N);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH = %s\\text{ cm}$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy hai điểm $M, N$ sao cho $M$ nằm giữa $H$ và $N$, biết $AM = %s\\text{ cm}$, $AN = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (fmt_num(h), fmt_num(m), fmt_num(n), tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $A$ đến đường thẳng $d$ bằng $%s\\text{ cm}$' % fmt_num(h),
        'Khoảng cách từ điểm $A$ đến đường thẳng $d$ bằng $%s\\text{ cm}$' % fmt_num(m)
    ]
    loigiai_nb_1 = ('Vì $AH \\perp d$ tại $H$ nên khoảng cách từ $A$ đến $d$ bằng độ dài đoạn vuông góc $AH = %s\\text{ cm}$.' % fmt_num(h))

    list_th_da_1 = [
        '\\True Góc $\\widehat{AMN}$ là góc tù và $AN > AM$',
        'Góc $\\widehat{AMN}$ là góc nhọn nên $AN < AM$'
    ]
    loigiai_th_1 = ('Trong $\\Delta AHM$ vuông tại $H$, góc $\\widehat{AMH}$ nhọn nên góc kề bù $\\widehat{AMN}$ là góc tù. Trong $\\Delta AMN$ tù tại $M$, cạnh đối diện $AN$ lớn hơn $AM$.')

    list_vd_da_1 = [
        '\\True Tổng độ dài hai đường xiên $AM + AN$ lớn hơn $%s\\text{ cm}$' % fmt_num(2 * h),
        'Tổng độ dài hai đường xiên $AM + AN$ nhỏ hơn $%s\\text{ cm}$' % fmt_num(2 * h)
    ]
    loigiai_vd_1 = ('Vì $AM > AH$ và $AN > AH$ nên $AM + AN > 2AH = %s\\text{ cm}$ (cụ thể $%s + %s = %s > %s$).'
                    % (fmt_num(2 * h), fmt_num(m), fmt_num(n), fmt_num(m + n), fmt_num(2 * h)))

    list_vdc_da_1 = [
        '\\True Khoảng cách từ điểm $M$ đến đường thẳng $d$ bằng $0\\text{ cm}$',
        'Khoảng cách từ điểm $M$ đến đường thẳng $d$ bằng độ dài đoạn $HM$'
    ]
    loigiai_vdc_1 = ('Vì điểm $M$ nằm trên đường thẳng $d$ nên theo chú ý, khoảng cách từ $M$ đến $d$ bằng $0\\text{ cm}$.')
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

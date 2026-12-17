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

def bt_dang6_p2_b4_c9_hh7(self):
    h = random.choice([Decimal('2.4'), Decimal('3.2'), Decimal('4.5')])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (A) at (1.5,2.7);\n'
        '\\coordinate (I) at (1.76,0.95);\n'
        '\\coordinate (P) at (1.76,0);\n'
        '\\coordinate (Q) at (2.43,1.88);\n'
        '\\coordinate (R) at (0.87,1.56);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(I) (C)--(I) (I)--(P) (I)--(Q) (I)--(R);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above left] {$I$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[above right] {$Q$};\n'
        '\\fill (R) circle (1pt) node[above left] {$R$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Trong $\\Delta ABC$, hai đường phân giác của các góc $B$ và $C$ cắt nhau tại $I$. Kẻ $IP \\perp BC$ ($P \\in BC$), $IQ \\perp AC$ ($Q \\in AC$), $IR \\perp AB$ ($R \\in AB$). Biết $IP = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s' % (fmt_num(h), tikz))

    list_nb_da_1 = [
        '\\True $IP = IR = %s\\text{ cm}$ vì $I$ nằm trên tia phân giác của góc $B$' % fmt_num(h),
        '$IP$ và $IR$ không nhất thiết bằng nhau'
    ]
    loigiai_nb_1 = ('Vì mọi điểm nằm trên tia phân giác của một góc thì cách đều hai cạnh của góc đó, nên $I$ nằm trên tia phân giác $\\widehat{B}$ suy ra $IP = IR = %s\\text{ cm}$.' % fmt_num(h))

    list_th_da_1 = [
        '\\True $IP = IQ = %s\\text{ cm}$ vì $I$ nằm trên tia phân giác của góc $C$' % fmt_num(h),
        '$IQ$ có độ dài lớn hơn $IP$'
    ]
    loigiai_th_1 = ('Tương tự, vì $I$ nằm trên tia phân giác $\\widehat{C}$ nên $I$ cách đều $BC$ và $AC$, suy ra $IP = IQ = %s\\text{ cm}$.' % fmt_num(h))

    list_vd_da_1 = [
        '\\True Từ $IR = IQ$, suy ra $I$ nằm trên tia phân giác của góc $A$',
        'Tia $AI$ không phải là tia phân giác của góc $A$'
    ]
    loigiai_vd_1 = ('Từ $IR = IP$ và $IQ = IP$ suy ra $IR = IQ$. Theo tính chất đảo (mọi điểm nằm trong góc cách đều hai cạnh của góc thì nằm trên tia phân giác của góc đó), điểm $I$ nằm trên tia phân giác của góc $A$.')

    list_vdc_da_1 = [
        '\\True Tổng độ dài $IP + IQ + IR = %s\\text{ cm}$' % fmt_num(3 * h),
        'Tổng độ dài $IP + IQ + IR = %s\\text{ cm}$' % fmt_num(2 * h)
    ]
    loigiai_vdc_1 = ('Ta có $IP = IQ = IR = %s\\text{ cm}$, nên $IP + IQ + IR = 3 \\cdot %s = %s\\text{ cm}$.' % (fmt_num(h), fmt_num(h), fmt_num(3 * h)))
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

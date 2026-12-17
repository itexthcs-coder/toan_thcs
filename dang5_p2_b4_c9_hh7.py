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

def bt_dang5_p2_b4_c9_hh7(self):
    ang_B = random.choice([38, 42, 46])
    ang_C = random.choice([26, 30, 34])
    ang_BGC = 180 - ang_B - ang_C
    bc = random.choice([8, 10, 12])
    min_sum = bc * 3 // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (2.8,2.6);\n'
        '\\coordinate (M) at (3.6,1.3);\n'
        '\\coordinate (N) at (1.4,1.3);\n'
        '\\coordinate (G) at (2.4,0.87);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M) (C)--(N);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[above left] {$N$};\n'
        '\\fill (G) circle (1pt) node[above] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có $BC = %s\\text{ cm}$, hai đường trung tuyến $BM$ ($M \\in AC$) và $CN$ ($N \\in AB$) cắt nhau tại $G$. Biết $\\widehat{GBC} = %s^{\\circ}$ và $\\widehat{GCB} = %s^{\\circ}$. Xét tính đúng sai của các khẳng định sau: %s' % (bc, ang_B, ang_C, tikz))

    list_nb_da_1 = [
        '\\True Số đo góc $\\widehat{BGC}$ bằng $%s^{\\circ}$' % ang_BGC,
        'Số đo góc $\\widehat{BGC}$ bằng $%s^{\\circ}$' % (ang_BGC - 10)
    ]
    loigiai_nb_1 = ('Trong $\\Delta GBC$, ta có $\\widehat{BGC} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.' % (ang_B, ang_C, ang_BGC))

    list_th_da_1 = [
        '\\True Trong $\\Delta GBC$, ta có $GB < GC < %s\\text{ cm}$' % bc,
        'Trong $\\Delta GBC$, ta có $GB > GC$'
    ]
    loigiai_th_1 = ('Trong $\\Delta GBC$, ta có $\\widehat{GCB} < \\widehat{GBC} < \\widehat{BGC}$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$), nên $GB < GC < BC = %s\\text{ cm}$.' % (ang_C, ang_B, ang_BGC, bc))

    list_vd_da_1 = [
        '\\True $BM < CN$ và $GM < GN$',
        '$BM > CN$ và $GM > GN$'
    ]
    loigiai_vd_1 = ('Vì $GB < GC$ mà $GB = \\dfrac{2}{3}BM = 2GM$, $GC = \\dfrac{2}{3}CN = 2GN$, nên $BM < CN$ và $GM < GN$.')

    list_vdc_da_1 = [
        '\\True Tổng độ dài hai trung tuyến $BM + CN$ lớn hơn $%s\\text{ cm}$' % min_sum,
        'Tổng độ dài hai trung tuyến $BM + CN$ nhỏ hơn $%s\\text{ cm}$' % min_sum
    ]
    loigiai_vdc_1 = ('Trong $\\Delta GBC$ có $GB + GC > BC = %s\\text{ cm}$, tức là $\\dfrac{2}{3}(BM + CN) > %s \\Rightarrow BM + CN > \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$.' % (bc, bc, bc, min_sum))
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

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

def bt_dang9_p2_b4_c9_hh7(self):
    h = random.choice([6, 9, 12, 15])
    r_in = h // 3
    r_out = 2 * r_in

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (A) at (2.0,3.46);\n'
        '\\coordinate (M) at (2.0,0);\n'
        '\\coordinate (N) at (3.0,1.73);\n'
        '\\coordinate (P) at (1.0,1.73);\n'
        '\\coordinate (G) at (2.0,1.15);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M) (B)--(N) (C)--(P);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[above left] {$P$};\n'
        '\\fill (G) circle (1pt) node[above left] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ đều có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$, biết $AM = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s' % (h, tikz))

    list_nb_da_1 = [
        '\\True Trọng tâm $G$ cũng là giao điểm của ba đường phân giác trong $\\Delta ABC$',
        'Giao điểm ba đường phân giác không trùng với trọng tâm $G$'
    ]
    loigiai_nb_1 = ('Theo Vận dụng 2 SGK: Trong tam giác đều $ABC$, mỗi đường trung tuyến đồng thời là đường phân giác (vì $\\Delta ABM = \\Delta ACM$...), nên giao điểm ba đường phân giác chính là trọng tâm $G$.')

    list_th_da_1 = [
        '\\True Điểm $G$ cách đều ba cạnh và cũng cách đều ba đỉnh của $\\Delta ABC$',
        'Điểm $G$ chỉ cách đều ba đỉnh chứ không cách đều ba cạnh'
    ]
    loigiai_th_1 = ('Vì $G$ là giao điểm ba đường phân giác nên $G$ cách đều ba cạnh; vì $AM = BN = CP = %s\\text{ cm}$ nên $GA = GB = GC = %s\\text{ cm}$, tức $G$ cách đều ba đỉnh.' % (h, r_out))

    list_vd_da_1 = [
        '\\True Số đo góc $\\widehat{BGC} = 120^{\\circ}$',
        'Số đo góc $\\widehat{BGC} = 90^{\\circ}$'
    ]
    loigiai_vd_1 = ('Vì $\\Delta ABC$ đều nên $\\widehat{A} = 60^{\\circ}$ và $\\widehat{GBC} = \\widehat{GCB} = 30^{\\circ}$, suy ra $\\widehat{BGC} = 180^{\\circ} - (30^{\\circ} + 30^{\\circ}) = 120^{\\circ}$.')

    list_vdc_da_1 = [
        '\\True Khoảng cách từ $G$ đến mỗi cạnh bằng $%s\\text{ cm}$ và đến mỗi đỉnh bằng $%s\\text{ cm}$' % (r_in, r_out),
        'Khoảng cách từ $G$ đến mỗi cạnh bằng $%s\\text{ cm}$' % r_out
    ]
    loigiai_vdc_1 = ('Vì $AM \\perp BC$ tại $M$ nên khoảng cách từ $G$ đến $BC$ (và đến hai cạnh còn lại) bằng $GM = \\dfrac{1}{3}AM = %s\\text{ cm}$, còn $GA = GB = GC = %s\\text{ cm}$.' % (r_in, r_out))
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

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

def bt_dang18_p2_b4_c9_hh7(self):
    ab, bc, am = random.choice([(5, 6, 4), (10, 12, 8)])
    ga = Fraction(2 * am, 3)
    gm = Fraction(am, 3)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (M) at (2.0,0);\n'
        '\\coordinate (A) at (2.0,2.7);\n'
        '\\coordinate (G) at (2.0,0.9);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (G) circle (1pt) node[right] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Mặt cắt một mái lều trại là $\\Delta ABC$ cân tại $A$ với hai mái bên $AB = AC = %s\\text{ m}$, nền rộng $BC = %s\\text{ m}$. Trục chống thẳng đứng nối đỉnh $A$ xuống trung điểm $M$ của nền $BC$ dài $AM = %s\\text{ m}$. Xét tính đúng sai của các khẳng định sau: %s' % (ab, bc, am, tikz))

    list_nb_da_1 = [
        '\\True Trục $AM$ vừa là đường trung tuyến vừa là đường phân giác xuất phát từ $A$ của $\\Delta ABC$',
        'Trục $AM$ chỉ là đường trung tuyến, không phải đường phân giác'
    ]
    loigiai_nb_1 = ('Vì $\\Delta ABC$ cân tại $A$ nên $\\Delta ABM = \\Delta ACM$ (c.c.c) $\\Rightarrow \\widehat{BAM} = \\widehat{CAM}$, tức $AM$ cũng là đường phân giác.')

    list_th_da_1 = [
        '\\True Điểm $I$ cách đều ba cạnh $AB, BC, CA$ (vị trí treo đèn lều) nằm ngay trên trục $AM$',
        'Điểm treo đèn $I$ cách đều ba cạnh nằm lệch khỏi trục $AM$'
    ]
    loigiai_th_1 = ('Theo Ví dụ 2 SGK, giao điểm ba đường phân giác của tam giác cân tại $A$ nằm trên đường trung tuyến $AM$.')

    list_vd_da_1 = [
        '\\True Trọng tâm $G$ của mặt cắt mái lều nằm trên $AM$, cách đỉnh $A$ bằng $%s\\text{ m}$ và cách nền $BC$ bằng $%s\\text{ m}$' % (fmt_num(ga), fmt_num(gm)),
        'Trọng tâm $G$ nằm ở trung điểm của trục $AM$, cách đỉnh $A$ bằng $%s\\text{ m}$' % (am // 2)
    ]
    loigiai_vd_1 = ('Vì $G$ là trọng tâm nên $GA = \\dfrac{2}{3} \\cdot %s = %s\\text{ m}$ và $GM = \\dfrac{1}{3} \\cdot %s = %s\\text{ m}$ (vì $AM \\perp BC$ nên $GM$ là khoảng cách đến nền $BC$).' % (am, fmt_num(ga), am, fmt_num(gm)))

    list_vdc_da_1 = [
        '\\True Hai khoảng cách từ trọng tâm $G$ tới hai chân mái $B$ và $C$ là bằng nhau ($GB = GC$)',
        'Khoảng cách từ $G$ tới $B$ lớn hơn tới $C$'
    ]
    loigiai_vdc_1 = ('Vì $\\Delta ABC$ cân tại $A$ nên hai trung tuyến $BM = CN$, suy ra $GB = \\dfrac{2}{3}BM = \\dfrac{2}{3}CN = GC$.')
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

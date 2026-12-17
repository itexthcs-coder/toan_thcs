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

def bt_dang17_p2_b4_c9_hh7(self):
    ang_A = random.choice([70, 80, 100])
    ang_BIC = 90 + ang_A // 2
    h = random.choice([120, 150, 200])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.5,2.6);\n'
        '\\coordinate (I) at (1.72,0.92);\n'
        '\\coordinate (H) at (1.72,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(I) (B)--(I) (C)--(I);\n'
        '\\draw[line width=1pt, dashed] (I)--(H);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above left] {$I$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Ba con đường thẳng đôi một giao nhau tạo thành $\\Delta ABC$ với góc tại ngã ba $A$ là $\\widehat{BAC} = %s^{\\circ}$. Ban quy hoạch cần xây một trạm cứu hỏa tại điểm $I$ bên trong khu vực sao cho khoảng cách từ trạm $I$ đến cả ba con đường $AB, BC, CA$ đều bằng nhau và bằng $%s\\text{ m}$. Xét tính đúng sai của các khẳng định sau: %s' % (ang_A, h, tikz))

    list_nb_da_1 = [
        '\\True Vị trí trạm $I$ phải là giao điểm của ba đường phân giác trong $\\Delta ABC$',
        'Vị trí trạm $I$ phải là trọng tâm của $\\Delta ABC$ (dù $\\Delta ABC$ không đều)'
    ]
    loigiai_nb_1 = ('Vì điểm đồng quy của ba đường phân giác cách đều ba cạnh của tam giác, nên $I$ phải là giao điểm ba đường phân giác trong $\\Delta ABC$.')

    list_th_da_1 = [
        '\\True Để xác định điểm $I$ trên bản đồ, chỉ cần vẽ giao điểm hai đường phân giác xuất phát từ $A$ và $B$',
        'Bắt buộc phải vẽ đủ cả ba đường phân giác mới tìm được điểm $I$'
    ]
    loigiai_th_1 = ('Vì ba đường phân giác đồng quy tại một điểm nên chỉ cần tìm giao điểm của hai đường phân giác là xác định được $I$.')

    list_vd_da_1 = [
        '\\True Góc tạo bởi hai tia phân giác từ $B$ và $C$ là $\\widehat{BIC} = %s^{\\circ}$' % ang_BIC,
        'Góc tạo bởi hai tia phân giác từ $B$ và $C$ là $\\widehat{BIC} = %s^{\\circ}$' % (180 - ang_A)
    ]
    loigiai_vd_1 = ('Ta có $\\widehat{IBC} + \\widehat{ICB} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$, suy ra $\\widehat{BIC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.' % (ang_A, (180 - ang_A) // 2, (180 - ang_A) // 2, ang_BIC))

    list_vdc_da_1 = [
        '\\True Tổng khoảng cách từ trạm $I$ tới ba con đường $AB, BC, CA$ bằng $%s\\text{ m}$' % (3 * h),
        'Khoảng cách từ trạm $I$ tới con đường $AB$ nhỏ hơn $%s\\text{ m}$' % h
    ]
    loigiai_vdc_1 = ('Vì $I$ cách đều ba cạnh cùng bằng $%s\\text{ m}$ nên tổng khoảng cách đến ba con đường bằng $3 \\cdot %s = %s\\text{ m}$.' % (h, h, 3 * h))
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

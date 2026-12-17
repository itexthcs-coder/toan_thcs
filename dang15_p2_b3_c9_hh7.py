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

def bt_dang15_p2_b3_c9_hh7(self):
    # (ab, bc, cd, da):
    # Case 1: (3, 7), (4, 8) => 4 < x < 10 AND 4 < x < 12 => 4 < x < 10 -> {5, 6, 7, 8, 9} (5 values)
    # Case 2: (4, 9), (2, 8) => 5 < x < 13 AND 6 < x < 10 => 6 < x < 10 -> {7, 8, 9} (3 values)
    ab, bc, cd, da = random.choice([
        (3, 7, 4, 8),
        (4, 9, 2, 8),
        (2, 6, 3, 8),
    ])
    l1, r1 = abs(bc - ab), ab + bc
    l2, r2 = abs(da - cd), cd + da
    l_int, r_int = max(l1, l2), min(r1, r2)
    vals = list(range(l_int + 1, r_int))
    v_str = '; '.join(str(v) for v in vals)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (1.5,2.2);\n'
        '\\coordinate (D) at (2.8,-2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hai tam giác $\\Delta ABC$ và $\\Delta ADC$ có chung cạnh $AC = x\\text{ cm}$ (tạo thành tứ giác $ABCD$ như hình vẽ), biết $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $DA = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (ab, bc, cd, da, tikz))

    list_nb_da_1 = [
        '\\True Trong $\\Delta ABC$, điều kiện của $x$ là $%s < x < %s$' % (l1, r1),
        'Trong $\\Delta ABC$, điều kiện của $x$ là $%s \\le x \\le %s$' % (l1, r1)
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$: $%s - %s < x < %s + %s \\Leftrightarrow %s < x < %s$.' % (bc, ab, bc, ab, l1, r1))

    list_th_da_1 = [
        '\\True Trong $\\Delta ADC$, điều kiện của $x$ là $%s < x < %s$' % (l2, r2),
        'Trong $\\Delta ADC$, điều kiện của $x$ là $%s < x < %s$' % (cd, da)
    ]
    loigiai_th_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ADC$: $%s - %s < x < %s + %s \\Leftrightarrow %s < x < %s$.' % (da, cd, da, cd, l2, r2))

    list_vd_da_1 = [
        '\\True Để đồng thời tồn tại cả hai tam giác thì $%s < x < %s$' % (l_int, r_int),
        'Để đồng thời tồn tại cả hai tam giác thì $%s < x < %s$' % (min(l1, l2), max(r1, r2))
    ]
    loigiai_vd_1 = ('Kết hợp $%s < x < %s$ và $%s < x < %s$, ta lấy phần giao là $%s < x < %s$.' % (l1, r1, l2, r2, l_int, r_int))

    list_vdc_da_1 = [
        '\\True Nếu $x$ là số nguyên thì tập các giá trị của $x$ là $\\{%s\\}$ (gồm $%s$ giá trị)' % (v_str, len(vals)),
        'Nếu $x$ là số nguyên thì không tồn tại giá trị nào của $x$'
    ]
    loigiai_vdc_1 = ('Với $%s < x < %s$ và $x \\in \\mathbb{Z}$ ta có $x \\in \\{%s\\}$, gồm $%s$ giá trị.' % (l_int, r_int, v_str, len(vals)))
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

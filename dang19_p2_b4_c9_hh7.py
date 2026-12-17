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

def bt_dang19_p2_b4_c9_hh7(self):
    bm, cn = random.choice([(9, 12), (12, 15), (9, 15)])
    gb, gm = 2 * bm // 3, bm // 3
    gc, gn = 2 * cn // 3, cn // 3
    low = abs(gc - gb)
    high = gb + gc

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.5,2.7);\n'
        '\\coordinate (M) at (2.95,1.35);\n'
        '\\coordinate (N) at (0.75,1.35);\n'
        '\\coordinate (G) at (1.97,0.9);\n'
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

    noidungcauhoi = ('Một khu đất hình $\\Delta ABC$ có hai lối đi dọc theo hai đường trung tuyến $BM = %s\\text{ m}$ ($M \\in AC$) và $CN = %s\\text{ m}$ ($N \\in AB$) cắt nhau tại trạm nghỉ $G$. Xét tính đúng sai của các khẳng định sau: %s' % (bm, cn, tikz))

    list_nb_da_1 = [
        '\\True Đường đi thẳng từ góc $A$ qua trạm nghỉ $G$ tới cạnh $BC$ đi qua trung điểm của cạnh $BC$',
        'Trạm nghỉ $G$ cách đều ba cạnh $AB, BC, CA$'
    ]
    loigiai_nb_1 = ('Vì $G$ là trọng tâm khu đất $\\Delta ABC$ nên tia $AG$ đi qua trung điểm của cạnh đối diện $BC$.')

    list_th_da_1 = [
        '\\True Đoạn đường từ góc $B$ tới trạm $G$ dài $%s\\text{ m}$ và đoạn $GM = %s\\text{ m}$' % (gb, gm),
        'Đoạn đường $GB = %s\\text{ m}$ và $GM = %s\\text{ m}$' % (gm, gb)
    ]
    loigiai_th_1 = ('Vì $G$ là trọng tâm nên $GB = \\dfrac{2}{3}BM = %s\\text{ m}$ và $GM = \\dfrac{1}{3}BM = %s\\text{ m}$.' % (gb, gm))

    list_vd_da_1 = [
        '\\True Đoạn đường từ góc $C$ tới trạm $G$ dài $%s\\text{ m}$ và đoạn $GN = %s\\text{ m}$' % (gc, gn),
        'Đoạn đường $GC = %s\\text{ m}$' % gn
    ]
    loigiai_vd_1 = ('Tương tự, $GC = \\dfrac{2}{3}CN = %s\\text{ m}$ và $GN = \\dfrac{1}{3}CN = %s\\text{ m}$.' % (gc, gn))

    list_vdc_da_1 = [
        '\\True Chiều dài hàng rào cạnh $BC$ luôn thỏa mãn $%s\\text{ m} < BC < %s\\text{ m}$' % (low, high),
        'Chiều dài cạnh $BC$ có thể bằng $%s\\text{ m}$' % high
    ]
    loigiai_vdc_1 = ('Trong $\\Delta GBC$, theo bất đẳng thức tam giác ta có $%s - %s < BC < %s + %s$, tức là $%s\\text{ m} < BC < %s\\text{ m}$.' % (gc, gb, gc, gb, low, high))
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

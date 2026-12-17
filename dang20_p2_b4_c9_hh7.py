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

def bt_dang20_p2_b4_c9_hh7(self):
    h = random.choice([24, 30, 36])
    r_in = h // 3
    r_out = 2 * r_in
    sum_gates = 3 * r_out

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

    noidungcauhoi = ('Một công viên có dạng tam giác đều $ABC$ với ba cổng đặt tại ba đỉnh $A, B, C$. Ba con đường trung tuyến $AM, BN, CP$ ($M \\in BC, N \\in AC, P \\in AB$) cùng dài $%s\\text{ m}$ và cắt nhau tại quảng trường $G$. Xét tính đúng sai của các khẳng định sau: %s' % (h, tikz))

    list_nb_da_1 = [
        '\\True Quảng trường $G$ vừa là trọng tâm, vừa là điểm cách đều ba cạnh hàng rào của công viên',
        'Quảng trường $G$ không cách đều ba cạnh hàng rào công viên'
    ]
    loigiai_nb_1 = ('Vì công viên hình tam giác đều $ABC$ nên ba đường trung tuyến cũng là ba đường phân giác, do đó trọng tâm $G$ trùng với điểm cách đều ba cạnh.')

    list_th_da_1 = [
        '\\True Khoảng cách từ quảng trường $G$ đến mỗi cạnh hàng rào bằng $%s\\text{ m}$' % r_in,
        'Khoảng cách từ quảng trường $G$ đến mỗi cạnh hàng rào bằng $%s\\text{ m}$' % r_out
    ]
    loigiai_th_1 = ('Trong tam giác đều $ABC$, $AM \\perp BC$ tại $M$ nên khoảng cách từ $G$ đến cạnh $BC$ (và các cạnh còn lại) bằng $GM = \\dfrac{1}{3}AM = \\dfrac{%s}{3} = %s\\text{ m}$.' % (h, r_in))

    list_vd_da_1 = [
        '\\True Khoảng cách từ mỗi cổng $A, B, C$ đến quảng trường $G$ đều bằng $%s\\text{ m}$' % r_out,
        'Khoảng cách từ cổng $A$ đến $G$ lớn hơn từ cổng $B$ đến $G$'
    ]
    loigiai_vd_1 = ('Vì $AM = BN = CP = %s\\text{ m}$ và $G$ là trọng tâm nên $GA = GB = GC = \\dfrac{2}{3} \\cdot %s = %s\\text{ m}$.' % (h, h, r_out))

    list_vdc_da_1 = [
        '\\True Tổng quãng đường $GA + GB + GC = %s\\text{ m}$ lớn hơn một nửa chu vi công viên' % sum_gates,
        'Tổng quãng đường $GA + GB + GC = %s\\text{ m}$ nhỏ hơn một nửa chu vi công viên' % sum_gates
    ]
    loigiai_vdc_1 = ('Ta có $GA + GB + GC = 3 \\cdot %s = %s\\text{ m}$. Theo bất đẳng thức tam giác $GA+GB>AB, GB+GC>BC, GC+GA>CA$, suy ra $GA + GB + GC > \\dfrac{AB+BC+CA}{2}$.' % (r_out, sum_gates))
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

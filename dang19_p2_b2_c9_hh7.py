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

def bt_dang19_p2_b2_c9_hh7(self):
    side_m = random.choice([12, 15, 18])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (2.0,0);\n'
        '\\coordinate (M) at (2.9,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (A) at (2.0,2.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một khu vườn hình tam giác cân $ABC$ ($AB = AC = %s\\text{ m}$), có cổng vào tại đỉnh $A$ và hàng rào đáy $BC$. Người ta dựng một đường cao $AH$ ($H \\in BC$) và lát một lối đi thẳng từ $A$ đến một điểm $M$ nằm giữa $B$ và $C$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (side_m, tikz))

    list_nb_da_1 = [
        '\\True Lối đi thẳng từ $A$ đến hàng rào $BC$ ngắn nhất khi $M$ trùng với chân đường vuông góc $H$',
        'Lối đi thẳng từ $A$ đến hàng rào $BC$ ngắn nhất khi $M$ trùng với $B$ hoặc $C$'
    ]
    loigiai_nb_1 = ('Vì $AH \\perp BC$ tại $H$ nên $AH$ là đoạn ngắn nhất nối từ đỉnh $A$ đến đường thẳng $BC$.')

    list_th_da_1 = [
        '\\True Nếu điểm $M$ nằm giữa $H$ và $C$ thì lối đi $AM$ dài hơn khoảng cách $AH$',
        'Nếu điểm $M$ nằm giữa $H$ và $C$ thì lối đi $AM$ ngắn hơn $AH$'
    ]
    loigiai_th_1 = ('Khi $M$ khác $H$ thì $AM$ là đường xiên nên $AM > AH$.')

    list_vd_da_1 = [
        '\\True Với mọi điểm $M$ nằm giữa $B$ và $C$, chiều dài lối đi $AM$ luôn nhỏ hơn $%s\\text{ m}$' % side_m,
        'Có vị trí điểm $M$ nằm giữa $B$ và $C$ sao cho chiều dài lối đi $AM$ bằng $%s\\text{ m}$' % side_m
    ]
    loigiai_vd_1 = ('Nếu $M \\equiv H$ thì $AM = AH < AB = %s\\text{ m}$. Nếu $M \\neq H$ (chẳng hạn $M$ nằm giữa $H$ và $C$), góc $\\widehat{AHM} = 90^{\\circ}$ nên $\\widehat{AMH} < 90^{\\circ} \\Rightarrow \\widehat{AMC} > 90^{\\circ}$, trong $\\Delta AMC$ có $AM < AC = %s\\text{ m}$.' % (side_m, side_m))

    list_vdc_da_1 = [
        '\\True Nếu bác nông dân có vật liệu đủ lát tối đa $%s\\text{ m}$ lối đi thẳng, bác luôn lát đủ từ $A$ đến bất kì điểm $M$ nào nằm giữa $B$ và $C$' % side_m,
        'Nếu bác nông dân có vật liệu đủ lát tối đa $%s\\text{ m}$ lối đi, bác chỉ lát được tới $M \\equiv H$ chứ không tới được các điểm khác giữa $B$ và $C$' % side_m
    ]
    loigiai_vdc_1 = ('Vì với mọi $M$ nằm giữa $B$ và $C$ ta luôn chứng minh được $AM < %s\\text{ m}$ nên lượng vật liệu tối đa $%s\\text{ m}$ luôn đủ lát nối từ $A$ đến $M$.' % (side_m, side_m))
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

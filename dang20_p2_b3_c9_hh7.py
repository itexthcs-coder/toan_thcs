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

def bt_dang20_p2_b3_c9_hh7(self):
    P = random.choice([28, 32, 40])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.2,0.2);\n'
        '\\coordinate (C) at (3.5,2.7);\n'
        '\\coordinate (D) at (0.5,2.4);\n'
        '\\coordinate (O) at (1.92,1.35);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (O) circle (1pt) node[above] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một sân khấu hình tứ giác $ABCD$ có chu vi bằng $%s\\text{ m}$. Ban tổ chức căng hai dải ruy-băng theo hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Xét tính đúng sai của các khẳng định sau: %s' % (P, tikz))

    list_nb_da_1 = [
        '\\True Mỗi dải ruy-băng $AC$ và $BD$ có chiều dài nhỏ hơn $%s\\text{ m}$' % half_P,
        'Dải ruy-băng $AC$ có thể dài hơn $%s\\text{ m}$' % half_P
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$ và $\\Delta ADC$: $2AC < AB + BC + CD + DA = %s \\Rightarrow AC < %s\\text{ m}$. Tương tự $BD < %s\\text{ m}$.' % (P, half_P, half_P))

    list_th_da_1 = [
        '\\True Tổng chiều dài hai dải ruy-băng $AC + BD$ luôn nhỏ hơn $%s\\text{ m}$' % P,
        'Tổng chiều dài $AC + BD$ luôn lớn hơn $%s\\text{ m}$' % P
    ]
    loigiai_th_1 = ('Vì $AC < %s\\text{ m}$ và $BD < %s\\text{ m}$ nên $AC + BD < %s\\text{ m}$.' % (half_P, half_P, P))

    list_vd_da_1 = [
        '\\True Tổng chiều dài hai dải ruy-băng $AC + BD$ luôn lớn hơn $%s\\text{ m}$' % half_P,
        'Tổng chiều dài hai dải ruy-băng $AC + BD$ luôn nhỏ hơn $%s\\text{ m}$' % half_P
    ]
    loigiai_vd_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta OAB, \\Delta OBC, \\Delta OCD, \\Delta ODA$ rồi cộng vế theo vế thu được $2(AC + BD) > %s\\text{ m} \\Rightarrow AC + BD > %s\\text{ m}$.' % (P, half_P))

    list_vdc_da_1 = [
        '\\True Nếu ban tổ chức chỉ chuẩn bị $%s\\text{ m}$ ruy-băng thì chắc chắn đủ trang trí cả hai đường chéo' % P,
        'Nếu ban tổ chức chỉ chuẩn bị $%s\\text{ m}$ ruy-băng thì chắc chắn đủ trang trí cả hai đường chéo' % half_P
    ]
    loigiai_vdc_1 = ('Vì $%s\\text{ m} < AC + BD < %s\\text{ m}$ nên dùng $%s\\text{ m}$ ruy-băng chắc chắn đủ cho cả hai đường chéo (còn $%s\\text{ m}$ chắc chắn không đủ).' % (half_P, P, P, half_P))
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

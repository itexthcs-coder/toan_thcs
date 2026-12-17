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

def bt_dang4_p2_b3_c9_hh7(self):
    ab, bc = random.choice([(2, 7), (3, 8), (3, 9)])
    low = bc - ab + 1
    high = ab + bc - 1
    cnt = high - low + 1
    cnt_strict_max = (bc - 1) - low + 1

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Biết độ dài cạnh $CA$ (tính theo $\\text{cm}$) là một số nguyên. Xét tính đúng sai của các khẳng định sau:' % (ab, bc))

    list_nb_da_1 = [
        '\\True Theo bất đẳng thức tam giác, $CA$ phải thỏa mãn $%s < CA < %s$' % (bc - ab, ab + bc),
        'Theo bất đẳng thức tam giác, $CA$ có thể bằng $%s\\text{ cm}$' % (bc - ab)
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác: $%s - %s < CA < %s + %s \\Leftrightarrow %s < CA < %s$.' % (bc, ab, bc, ab, bc - ab, ab + bc))

    list_th_da_1 = [
        '\\True Có tất cả $%s$ giá trị nguyên có thể có của độ dài cạnh $CA$' % cnt,
        'Chỉ có duy nhất $1$ giá trị nguyên có thể có của độ dài cạnh $CA$'
    ]
    loigiai_th_1 = ('Vì $%s < CA < %s$ và $CA \\in \\mathbb{Z}$ nên $CA \\in \\{%s; \\dots; %s\\}$, gồm $%s$ giá trị.' % (bc - ab, ab + bc, low, high, cnt))

    list_vd_da_1 = [
        '\\True Nếu biết thêm $\\Delta ABC$ là tam giác cân thì bắt buộc $CA = %s\\text{ cm}$' % bc,
        'Nếu biết thêm $\\Delta ABC$ là tam giác cân thì $CA$ có thể bằng $%s\\text{ cm}$' % ab
    ]
    loigiai_vd_1 = ('Vì $%s < %s < %s$ nên giá trị $CA = %s\\text{ cm}$ không nằm trong khoảng này; chỉ có $CA = BC = %s\\text{ cm}$ thỏa mãn.' % (ab, bc - ab, ab + bc, ab, bc))

    list_vdc_da_1 = [
        '\\True Nếu biết $BC$ lớn hơn hẳn hai cạnh còn lại ($CA < BC$) thì có $%s$ giá trị nguyên thỏa mãn cho $CA$' % cnt_strict_max,
        'Nếu biết $BC$ lớn hơn hẳn hai cạnh còn lại thì chỉ có $1$ giá trị nguyên của $CA$'
    ]
    loigiai_vdc_1 = ('Khi $CA < %s$ và $%s < CA < %s$ thì $CA \\in \\{%s; \\dots; %s\\}$, gồm $%s$ giá trị nguyên.' % (bc, bc - ab, ab + bc, low, bc - 1, cnt_strict_max))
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

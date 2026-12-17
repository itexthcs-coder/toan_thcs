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

def bt_dang2_p2_b3_c9_hh7(self):
    a, b = random.choice([
        (Decimal('3.2'), Decimal('6.5')),
        (Decimal('4.4'), Decimal('7.8')),
        (Decimal('2.6'), Decimal('5.9')),
    ])
    diff_ab = b - a
    sum_ab = a + b
    x_min = int(diff_ab) + 1
    x_max = int(sum_ab)
    P_min_bound = 2 * b
    P_max_bound = 2 * sum_ab

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Gọi $x$ (tính theo $\\text{cm}$) là độ dài cạnh $BC$. Xét tính đúng sai của các khẳng định sau:'
                     % (fmt_num(a), fmt_num(b)))

    list_nb_da_1 = [
        '\\True Độ dài $x$ phải thỏa mãn bất đẳng thức $%s < x < %s$' % (fmt_num(diff_ab), fmt_num(sum_ab)),
        'Độ dài $x$ có thể nhận giá trị bằng $%s\\text{ cm}$ hoặc $%s\\text{ cm}$' % (fmt_num(diff_ab), fmt_num(sum_ab))
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$: $%s - %s < x < %s + %s$, tức là $%s < x < %s$. Hai đầu mút $%s$ và $%s$ không được nhận.' % (fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(diff_ab), fmt_num(sum_ab), fmt_num(diff_ab), fmt_num(sum_ab)))

    list_th_da_1 = [
        '\\True Nếu $x$ là một số nguyên thì giá trị nhỏ nhất của $x$ là $%s$' % x_min,
        'Nếu $x$ là một số nguyên thì giá trị nhỏ nhất của $x$ là $%s$' % (x_min - 1)
    ]
    loigiai_th_1 = ('Vì $x > %s$ và $x \\in \\mathbb{Z}$ nên giá trị nguyên nhỏ nhất của $x$ là $%s$.' % (fmt_num(diff_ab), x_min))

    list_vd_da_1 = [
        '\\True Nếu $x$ là một số nguyên thì giá trị lớn nhất của $x$ là $%s$' % x_max,
        'Nếu $x$ là một số nguyên thì giá trị lớn nhất của $x$ là $%s$' % (x_max - 1)
    ]
    loigiai_vd_1 = ('Vì $x < %s$ và $x \\in \\mathbb{Z}$ nên giá trị nguyên lớn nhất của $x$ là $%s$.' % (fmt_num(sum_ab), x_max))

    list_vdc_da_1 = [
        '\\True Chu vi của $\\Delta ABC$ luôn lớn hơn $%s\\text{ cm}$ và nhỏ hơn $%s\\text{ cm}$' % (fmt_num(P_min_bound), fmt_num(P_max_bound)),
        'Chu vi của $\\Delta ABC$ có thể lớn hơn $%s\\text{ cm}$' % fmt_num(P_max_bound)
    ]
    loigiai_vdc_1 = ('Cộng $AB + AC = %s$ vào các vế của $%s < x < %s$, ta được $%s < AB + AC + BC < %s$.' % (fmt_num(sum_ab), fmt_num(diff_ab), fmt_num(sum_ab), fmt_num(P_min_bound), fmt_num(P_max_bound)))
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

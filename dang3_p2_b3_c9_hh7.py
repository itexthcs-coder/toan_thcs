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

def bt_dang3_p2_b3_c9_hh7(self):
    a1, b1 = random.choice([(4, 7), (5, 8), (6, 9)])
    a2, b2 = random.choice([(3, 7), (4, 9), (5, 11)])
    p1_a = 2 * a1 + b1
    p1_b = 2 * b1 + a1
    p2_b = 2 * b2 + a2

    noidungcauhoi = ('Xét hai tam giác cân: $\\Delta ABC$ cân có hai cạnh dài $%s\\text{ cm}$ và $%s\\text{ cm}$; $\\Delta MNP$ cân có hai cạnh dài $%s\\text{ cm}$ và $%s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau:'
                     % (a1, b1, a2, b2))

    list_nb_da_1 = [
        '\\True Trong $\\Delta ABC$, độ dài cạnh bên có thể bằng $%s\\text{ cm}$ (với cạnh đáy $%s\\text{ cm}$)' % (a1, b1),
        'Trong $\\Delta ABC$, độ dài cạnh bên không thể bằng $%s\\text{ cm}$' % a1
    ]
    loigiai_nb_1 = ('Với $\\Delta ABC$, nếu cạnh bên là $%s\\text{ cm}$ và cạnh đáy là $%s\\text{ cm}$ thì $%s + %s = %s > %s$, thỏa mãn bất đẳng thức tam giác.' % (a1, b1, a1, a1, 2 * a1, b1))

    list_th_da_1 = [
        '\\True Trong $\\Delta ABC$, độ dài cạnh bên cũng có thể bằng $%s\\text{ cm}$ (khi đó chu vi là $%s\\text{ cm}$)' % (b1, p1_b),
        'Trong $\\Delta ABC$, chỉ có duy nhất một giá trị chu vi khả dĩ là $%s\\text{ cm}$' % p1_a
    ]
    loigiai_th_1 = ('Với $\\Delta ABC$, nếu cạnh bên là $%s\\text{ cm}$ và cạnh đáy là $%s\\text{ cm}$ thì $%s + %s > %s$ (thỏa mãn), cho chu vi $%s\\text{ cm}$. Vậy $\\Delta ABC$ có 2 chu vi có thể có.' % (b1, a1, b1, a1, b1, p1_b))

    list_vd_da_1 = [
        '\\True Trong $\\Delta MNP$, độ dài cạnh bên bắt buộc phải là $%s\\text{ cm}$ và chu vi bằng $%s\\text{ cm}$' % (b2, p2_b),
        'Trong $\\Delta MNP$, độ dài cạnh bên có thể bằng $%s\\text{ cm}$' % a2
    ]
    loigiai_vd_1 = ('Với $\\Delta MNP$, nếu cạnh bên là $%s\\text{ cm}$ và đáy là $%s\\text{ cm}$ thì $%s + %s = %s < %s$ (vô lí). Do đó cạnh bên bắt buộc là $%s\\text{ cm}$, đáy $%s\\text{ cm}$, chu vi là $%s\\text{ cm}$.' % (a2, b2, a2, a2, 2 * a2, b2, b2, a2, p2_b))

    list_vdc_da_1 = [
        '\\True Hiệu giữa hai giá trị chu vi có thể có của $\\Delta ABC$ bằng $%s\\text{ cm}$' % (p1_b - p1_a),
        'Hiệu giữa hai giá trị chu vi có thể có của $\\Delta ABC$ bằng $%s\\text{ cm}$' % (b1 - a1 + 2)
    ]
    loigiai_vdc_1 = ('Hai chu vi của $\\Delta ABC$ là $%s\\text{ cm}$ và $%s\\text{ cm}$, nên hiệu giữa chúng bằng $%s - %s = %s\\text{ cm}$.' % (p1_b, p1_a, p1_b, p1_a, p1_b - p1_a))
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

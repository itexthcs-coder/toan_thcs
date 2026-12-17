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

def bt_dang1_p2_b3_c9_hh7(self):
    t1 = random.choice([(3, 4, 6), (4, 5, 7)])
    t2 = random.choice([(2, 3, 5), (3, 5, 8)])
    t3 = random.choice([(2, 4, 7), (3, 6, 10)])
    t4 = random.choice([(Decimal('3.5'), Decimal('3.5'), Decimal('5')), (Decimal('4.5'), Decimal('4.5'), Decimal('6'))])

    def ft(t):
        return '$%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$' % (fmt_num(t[0]), fmt_num(t[1]), fmt_num(t[2]))

    noidungcauhoi = ('Cho bốn bộ ba độ dài đoạn thẳng sau:\\\\\\\\\n'
                     '(1) %s; (2) %s; (3) %s; (4) %s.\\\\\n'
                     'Xét tính đúng sai của các khẳng định sau:' % (ft(t1), ft(t2), ft(t3), ft(t4)))

    list_nb_da_1 = [
        '\\True Bộ (1) là độ dài ba cạnh của một tam giác vì $%s + %s > %s$' % (fmt_num(t1[0]), fmt_num(t1[1]), fmt_num(t1[2])),
        'Bộ (1) không phải là độ dài ba cạnh của một tam giác'
    ]
    loigiai_nb_1 = ('Xét bộ (1): độ dài lớn nhất là $%s\\text{ cm}$ nhỏ hơn tổng hai độ dài còn lại $%s + %s = %s\\text{ cm}$, nên bộ (1) lập thành một tam giác.' % (t1[2], t1[0], t1[1], t1[0] + t1[1]))

    list_th_da_1 = [
        '\\True Bộ (2) không lập thành tam giác vì ba đầu mút khi ghép lại sẽ thẳng hàng ($%s + %s = %s$)' % (t2[0], t2[1], t2[2]),
        'Bộ (2) lập thành một tam giác vì $%s + %s = %s$' % (t2[0], t2[1], t2[2])
    ]
    loigiai_th_1 = ('Ở bộ (2), tổng hai cạnh nhỏ bằng cạnh lớn nhất ($%s + %s = %s$), vi phạm bất đẳng thức tam giác nên không tạo thành tam giác.' % (t2[0], t2[1], t2[2]))

    list_vd_da_1 = [
        '\\True Bộ (3) vi phạm bất đẳng thức tam giác vì $%s + %s < %s$' % (t3[0], t3[1], t3[2]),
        'Bộ (3) thỏa mãn điều kiện hiệu hai cạnh nên lập thành một tam giác'
    ]
    loigiai_vd_1 = ('Ở bộ (3), ta có $%s + %s = %s < %s$ nên bộ (3) không là ba cạnh của một tam giác.' % (t3[0], t3[1], t3[0] + t3[1], t3[2]))

    list_vdc_da_1 = [
        '\\True Bộ (4) lập thành một tam giác cân có chu vi bằng $%s\\text{ cm}$' % fmt_num(t4[0] + t4[1] + t4[2]),
        'Bộ (4) không lập thành tam giác vì có hai cạnh bằng nhau'
    ]
    loigiai_vdc_1 = ('Ở bộ (4), độ dài lớn nhất là $%s\\text{ cm} < %s + %s = %s\\text{ cm}$ nên lập thành tam giác cân có chu vi $%s\\text{ cm}$.' % (fmt_num(t4[2]), fmt_num(t4[0]), fmt_num(t4[1]), fmt_num(t4[0] + t4[1]), fmt_num(t4[0] + t4[1] + t4[2])))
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

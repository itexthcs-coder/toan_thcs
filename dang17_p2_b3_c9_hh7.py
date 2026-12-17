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

def bt_dang17_p2_b3_c9_hh7(self):
    a, b = random.choice([(6, 10), (7, 12), (8, 13)])
    c_min = b - a + 1
    c_max = a + b - 1
    P_max_bound = 2 * (a + b)

    noidungcauhoi = ('Để làm khung diều hình tam giác, bạn Hùng đã có hai thanh tre dài $%s\\text{ dm}$ và $%s\\text{ dm}$, và cần chọn một thanh tre thứ ba có độ dài nguyên (theo $\\text{dm}$). Xét tính đúng sai của các khẳng định sau:' % (a, b))

    list_nb_da_1 = [
        '\\True Độ dài thanh tre thứ ba phải lớn hơn $%s\\text{ dm}$ và nhỏ hơn $%s\\text{ dm}$' % (b - a, a + b),
        'Thanh tre thứ ba chỉ cần dài lớn hơn $%s\\text{ dm}$ là đủ ghép thành tam giác' % (b - a)
    ]
    loigiai_nb_1 = ('Theo bất đẳng thức tam giác, thanh thứ ba $c$ phải thỏa mãn $%s - %s < c < %s + %s \\Leftrightarrow %s < c < %s$.' % (b, a, b, a, b - a, a + b))

    list_th_da_1 = [
        '\\True Thanh tre dài đúng $%s\\text{ dm}$ không thể ghép cùng hai thanh trên thành tam giác' % (a + b),
        'Có thể chọn thanh tre thứ ba dài $%s\\text{ dm}$ để ghép thành tam giác' % (a + b)
    ]
    loigiai_th_1 = ('Nếu chọn thanh dài $%s\\text{ dm}$ thì $%s + %s = %s$, ba đầu thanh sẽ thẳng hàng nên không tạo được hình tam giác.' % (a + b, a, b, a + b))

    list_vd_da_1 = [
        '\\True Thanh tre thứ ba ngắn nhất chọn được dài $%s\\text{ dm}$ và dài nhất chọn được dài $%s\\text{ dm}$' % (c_min, c_max),
        'Thanh tre thứ ba dài nhất chọn được dài $%s\\text{ dm}$' % (a + b)
    ]
    loigiai_vd_1 = ('Vì $%s < c < %s$ và $c$ nguyên nên giá trị nhỏ nhất là $c = %s\\text{ dm}$ và lớn nhất là $c = %s\\text{ dm}$.' % (b - a, a + b, c_min, c_max))

    list_vdc_da_1 = [
        '\\True Chu vi của khung diều hình tam giác tạo thành luôn nhỏ hơn $%s\\text{ dm}$' % P_max_bound,
        'Chu vi của khung diều có thể đạt tới $%s\\text{ dm}$' % P_max_bound
    ]
    loigiai_vdc_1 = ('Chu vi khung là $%s + %s + c < %s + %s = %s\\text{ dm}$.' % (a, b, a + b, a + b, P_max_bound))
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

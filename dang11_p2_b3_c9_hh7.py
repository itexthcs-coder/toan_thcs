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

def bt_dang11_p2_b3_c9_hh7(self):
    # (x+3), (x+5), (2x+4) -> sum first two = 2x+8 > 2x+4; diff |(x+5)-(x+3)| = 2 < 2x+4; |(2x+4)-(x+3)| = x+1 < x+5. Always triangle for x > 0!
    a, b, c, diff_12 = random.choice([
        (3, 5, 4, 2),
        (4, 6, 5, 2),
        (2, 5, 3, 3),
    ])
    x0 = random.choice([2, 3])
    s1, s2, s3 = x0 + a, x0 + b, 2 * x0 + c
    max_s = max(s1, s2, s3)
    max_name = 'cạnh thứ ba dài $%s\\text{ cm}$' % s3 if s3 == max_s else 'cạnh thứ hai dài $%s\\text{ cm}$' % s2

    noidungcauhoi = ('Cho ba đoạn thẳng có độ dài lần lượt là $(x + %s)\\text{ cm}$; $(x + %s)\\text{ cm}$ và $(2x + %s)\\text{ cm}$ với $x > 0$. Xét tính đúng sai của các khẳng định sau:' % (a, b, c))

    list_nb_da_1 = [
        '\\True Tổng độ dài hai đoạn thẳng đầu luôn lớn hơn độ dài đoạn thẳng thứ ba với mọi $x > 0$',
        'Tổng độ dài hai đoạn thẳng đầu nhỏ hơn độ dài đoạn thẳng thứ ba khi $x > 0$'
    ]
    loigiai_nb_1 = ('Ta có $(x + %s) + (x + %s) = 2x + %s > 2x + %s$ (vì $%s > %s$) với mọi $x > 0$.' % (a, b, a + b, c, a + b, c))

    list_th_da_1 = [
        '\\True Ba đoạn thẳng đã cho luôn là độ dài ba cạnh của một tam giác với mọi $x > 0$',
        'Chỉ khi $x > 5$ thì ba đoạn thẳng mới lập thành một tam giác'
    ]
    loigiai_th_1 = ('Kiểm tra đủ ba bất đẳng thức với $x > 0$: $(x+%s)+(x+%s) = 2x+%s > 2x+%s$; $(x+%s)+(2x+%s) = 3x+%s > x+%s$; $(x+%s)+(2x+%s) = 3x+%s > x+%s$. Vậy luôn lập thành tam giác với mọi $x > 0$.' % (a, b, a+b, c, a, c, a+c, b, b, c, b+c, a))

    list_vd_da_1 = [
        '\\True Chu vi của tam giác tạo thành được biểu diễn là $(4x + %s)\\text{ cm}$' % (a + b + c),
        'Chu vi của tam giác tạo thành không phụ thuộc vào $x$'
    ]
    loigiai_vd_1 = ('Chu vi tam giác bằng $(x + %s) + (x + %s) + (2x + %s) = 4x + %s\\text{ cm}$.' % (a, b, c, a + b + c))

    list_vdc_da_1 = [
        '\\True Khi $x = %s$, góc lớn nhất của tam giác đối diện với %s' % (x0, max_name),
        'Khi $x = %s$, ba đoạn thẳng lập thành một tam giác đều' % x0
    ]
    loigiai_vdc_1 = ('Khi $x = %s$, độ dài ba cạnh là $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$, cạnh lớn nhất là $%s\\text{ cm}$ nên góc đối diện cạnh này là góc lớn nhất.' % (x0, s1, s2, s3, max_s))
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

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

def bt_dang13_p2_b3_c9_hh7(self):
    a, b, c = random.choice([(5, 7, 10), (4, 6, 8), (6, 9, 11)])
    P = a + b + c
    half_P = P // 2

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $CA = %s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau:' % (a, b, c))

    list_nb_da_1 = [
        '\\True Ba độ dài đã cho lập thành một tam giác vì $%s + %s > %s$' % (a, b, c),
        'Ba độ dài đã cho không thể lập thành một tam giác'
    ]
    loigiai_nb_1 = ('Vì $%s + %s = %s > %s$ nên ba độ dài đã cho thỏa mãn bất đẳng thức tam giác.' % (a, b, a + b, c))

    list_th_da_1 = [
        '\\True Trong $\\Delta ABC$, góc $\\widehat{B}$ là góc lớn nhất và góc $\\widehat{C}$ là góc nhỏ nhất',
        'Trong $\\Delta ABC$, góc $\\widehat{A}$ là góc nhỏ nhất'
    ]
    loigiai_th_1 = ('Vì $AB < BC < CA$ ($%s < %s < %s$) nên các góc đối diện tương ứng thỏa mãn $\\widehat{C} < \\widehat{A} < \\widehat{B}$.' % (a, b, c))

    list_vd_da_1 = [
        '\\True Chu vi $\\Delta ABC$ bằng $%s\\text{ cm}$ và mỗi cạnh của tam giác đều nhỏ hơn $%s\\text{ cm}$' % (P, half_P),
        'Trong $\\Delta ABC$, có một cạnh lớn hơn $%s\\text{ cm}$' % half_P
    ]
    loigiai_vd_1 = ('Chu vi tam giác là $%s + %s + %s = %s\\text{ cm}$, nửa chu vi là $%s\\text{ cm}$. Vì mỗi cạnh nhỏ hơn tổng hai cạnh còn lại nên hai lần mỗi cạnh nhỏ hơn chu vi, tức mỗi cạnh đều nhỏ hơn $%s\\text{ cm}$.' % (a, b, c, P, half_P, half_P))

    list_vdc_da_1 = [
        '\\True Kẻ đoạn thẳng $BD$ nối đỉnh $B$ với một điểm $D$ nằm giữa $A$ và $C$, khi đó $BD < %s\\text{ cm}$' % half_P,
        'Kẻ đoạn thẳng $BD$ nối đỉnh $B$ với một điểm $D$ nằm giữa $A$ và $C$, có thể có $BD = %s\\text{ cm}$' % half_P
    ]
    loigiai_vdc_1 = ('Theo Bài 9.13 SGK, đoạn thẳng nối đỉnh với một điểm trên cạnh đối diện luôn nhỏ hơn nửa chu vi $\\dfrac{%s}{2} = %s\\text{ cm}$.' % (P, half_P))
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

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

def bt_dang10_p2_b4_c9_hh7(self):
    k = random.choice([2, 3, 4])
    am = 3 * k
    bn = random.choice([9, 12])
    ga = 2 * k
    gb = 2 * bn // 3

    noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $AM = %s\\text{ cm}$ và $BN = %s\\text{ cm}$ cắt nhau tại trọng tâm $G$. Gọi $K$ là trung điểm của đoạn thẳng $GA$. Xét tính đúng sai của các khẳng định sau:' % (am, bn))

    list_nb_da_1 = [
        '\\True $GA = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (ga, k),
        '$GA = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (k, ga)
    ]
    loigiai_nb_1 = ('Vì $G$ là trọng tâm nên $GA = \\dfrac{2}{3}AM = %s\\text{ cm}$ và $GM = \\dfrac{1}{3}AM = %s\\text{ cm}$.' % (ga, k))

    list_th_da_1 = [
        '\\True $AK = KG = GM = %s\\text{ cm}$, nên $G$ là trung điểm của $KM$' % k,
        '$G$ là trung điểm của $AM$'
    ]
    loigiai_th_1 = ('Vì $K$ là trung điểm $GA$ nên $AK = KG = \\dfrac{%s}{2} = %s\\text{ cm} = GM$. Vì $G$ nằm giữa $K$ và $M$ nên $G$ là trung điểm của $KM$.' % (ga, k))

    list_vd_da_1 = [
        '\\True Độ dài cạnh $AB$ luôn nhỏ hơn $%s\\text{ cm}$' % (ga + gb),
        'Độ dài cạnh $AB$ có thể bằng $%s\\text{ cm}$' % (ga + gb)
    ]
    loigiai_vd_1 = ('Ta có $GB = \\dfrac{2}{3}BN = %s\\text{ cm}$. Trong $\\Delta GAB$, theo bất đẳng thức tam giác thì $AB < GA + GB = %s + %s = %s\\text{ cm}$.' % (gb, ga, gb, ga + gb))

    list_vdc_da_1 = [
        '\\True Độ dài cạnh $AB$ luôn lớn hơn $%s\\text{ cm}$' % abs(gb - ga),
        'Độ dài cạnh $AB$ luôn nhỏ hơn $%s\\text{ cm}$' % abs(gb - ga)
    ]
    loigiai_vdc_1 = ('Theo tính chất bất đẳng thức tam giác trong $\\Delta GAB$, $AB > |GB - GA| = |%s - %s| = %s\\text{ cm}$.' % (gb, ga, abs(gb - ga)))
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

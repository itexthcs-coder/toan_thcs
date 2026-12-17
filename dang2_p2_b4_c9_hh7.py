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

def bt_dang2_p2_b4_c9_hh7(self):
    k = random.choice([2, 3, 4])
    am = 3 * k

    noidungcauhoi = ('Cho $\\Delta ABC$ có đường trung tuyến $AM = %s\\text{ cm}$. Trên đoạn thẳng $AM$ lấy điểm $G$ sao cho $GA = 2GM$. Gọi $N$ là giao điểm của tia $BG$ với cạnh $AC$, $P$ là giao điểm của tia $CG$ với cạnh $AB$, và gọi $K$ là trung điểm của đoạn thẳng $AG$. Xét tính đúng sai của các khẳng định sau:'
                     % am)

    list_nb_da_1 = [
        '\\True Điểm $G$ chính là trọng tâm của $\\Delta ABC$',
        'Điểm $G$ là trung điểm của đoạn thẳng $AM$'
    ]
    loigiai_nb_1 = ('Vì $G$ nằm trên trung tuyến $AM$ và $GA = 2GM$ nên $GA = \\dfrac{2}{3}AM$, do đó $G$ là trọng tâm của $\\Delta ABC$.')

    list_th_da_1 = [
        '\\True $N$ là trung điểm của $AC$ và $P$ là trung điểm của $AB$',
        '$BN$ là đường phân giác góc $B$ chứ không phải đường trung tuyến'
    ]
    loigiai_th_1 = ('Vì ba đường trung tuyến của $\\Delta ABC$ cùng đi qua trọng tâm $G$, nên đường trung tuyến từ $B$ và $C$ phải đi qua $G$, tức là $N$ là trung điểm $AC$ và $P$ là trung điểm $AB$.')

    list_vd_da_1 = [
        '\\True $BG = \\dfrac{2}{3}BN$ và $PG = \\dfrac{1}{2}CG$',
        '$BG = \\dfrac{1}{3}BN$ và $PG = 2CG$'
    ]
    loigiai_vd_1 = ('Vì $G$ là trọng tâm $\\Delta ABC$ nên $BG = \\dfrac{2}{3}BN$ và $CG = 2PG \\Rightarrow PG = \\dfrac{1}{2}CG$.')

    list_vdc_da_1 = [
        '\\True $AK = KG = GM = %s\\text{ cm}$, do đó $G$ là trung điểm của $KM$' % k,
        '$AK = %s\\text{ cm}$ và $GM = %s\\text{ cm}$' % (k, 2 * k)
    ]
    loigiai_vdc_1 = ('Ta có $GM = \\dfrac{1}{3}AM = %s\\text{ cm}$, $GA = 2GM = %s\\text{ cm}$. Vì $K$ là trung điểm $AG$ nên $AK = KG = \\dfrac{%s}{2} = %s\\text{ cm} = GM$. Vậy $G$ là trung điểm $KM$.' % (k, 2 * k, 2 * k, k))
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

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

def bt_dang11_p2_b4_c9_hh7(self):
    P = random.choice([20, 24, 28, 32])
    half_P = P // 2
    three_quarter_P = P * 3 // 4

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$, ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$. Xét tính đúng sai của các khẳng định sau:' % P)

    list_nb_da_1 = [
        '\\True Trong các tam giác $GAB, GBC, GCA$, ta có $GA + GB > AB$, $GB + GC > BC$, $GC + GA > CA$',
        'Trong $\\Delta GAB$, ta có $GA + GB < AB$'
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho ba tam giác $GAB, GBC, GCA$ ta luôn có tổng hai cạnh lớn hơn cạnh còn lại.')

    list_th_da_1 = [
        '\\True Tổng $GA + GB + GC$ lớn hơn $%s\\text{ cm}$' % half_P,
        'Tổng $GA + GB + GC$ nhỏ hơn $%s\\text{ cm}$' % half_P
    ]
    loigiai_th_1 = ('Cộng $GA + GB > AB$, $GB + GC > BC$, $GC + GA > CA$ được $2(GA + GB + GC) > %s \\Rightarrow GA + GB + GC > %s\\text{ cm}$.' % (P, half_P))

    list_vd_da_1 = [
        '\\True Tổng độ dài ba đường trung tuyến $AM + BN + CP$ lớn hơn $%s\\text{ cm}$' % three_quarter_P,
        'Tổng độ dài ba đường trung tuyến $AM + BN + CP$ nhỏ hơn $%s\\text{ cm}$' % three_quarter_P
    ]
    loigiai_vd_1 = ('Vì $GA = \\dfrac{2}{3}AM$, $GB = \\dfrac{2}{3}BN$, $GC = \\dfrac{2}{3}CP$ nên $\\dfrac{2}{3}(AM + BN + CP) > %s \\Rightarrow AM + BN + CP > \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$.' % (half_P, half_P, three_quarter_P))

    list_vdc_da_1 = [
        '\\True Tổng độ dài ba đường trung tuyến $AM + BN + CP$ luôn nhỏ hơn $%s\\text{ cm}$' % P,
        'Tổng độ dài ba đường trung tuyến $AM + BN + CP$ có thể lớn hơn $%s\\text{ cm}$' % P
    ]
    loigiai_vdc_1 = ('Ta đã biết mỗi đường trung tuyến nhỏ hơn nửa tổng hai cạnh kề ($AM < \\dfrac{AB+AC}{2}$, $BN < \\dfrac{BA+BC}{2}$, $CP < \\dfrac{CA+CB}{2}$). Cộng ba vế thu được $AM + BN + CP < %s\\text{ cm}$.' % P)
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

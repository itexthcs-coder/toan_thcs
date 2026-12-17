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

def bt_dang7_p2_b4_c9_hh7(self):
    ang_A = random.choice([64, 76, 88, 104])
    half_A = ang_A // 2
    sum_half_BC = (180 - ang_A) // 2
    ang_BIC = 180 - sum_half_BC

    noidungcauhoi = ('Cho $\\Delta ABC$ có $\\widehat{BAC} = %s^{\\circ}$. Gọi $I$ là giao điểm của ba đường phân giác trong $\\Delta ABC$. Xét tính đúng sai của các khẳng định sau:' % ang_A)

    list_nb_da_1 = [
        '\\True Tổng hai góc $\\widehat{IBC} + \\widehat{ICB} = %s^{\\circ}$' % sum_half_BC,
        'Tổng hai góc $\\widehat{IBC} + \\widehat{ICB} = %s^{\\circ}$' % (180 - ang_A)
    ]
    loigiai_nb_1 = ('Trong $\\Delta ABC$ có $\\widehat{B} + \\widehat{C} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$. Do $BI, CI$ là phân giác nên $\\widehat{IBC} + \\widehat{ICB} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.' % (ang_A, 180 - ang_A, 180 - ang_A, sum_half_BC))

    list_th_da_1 = [
        '\\True Số đo góc $\\widehat{BIC}$ bằng $%s^{\\circ}$ (là góc tù)' % ang_BIC,
        'Số đo góc $\\widehat{BIC}$ là một góc nhọn bằng $%s^{\\circ}$' % (180 - ang_BIC)
    ]
    loigiai_th_1 = ('Trong $\\Delta IBC$, $\\widehat{BIC} = 180^{\\circ} - (%s^{\\circ}) = %s^{\\circ} > 90^{\\circ}$.' % (sum_half_BC, ang_BIC))

    list_vd_da_1 = [
        '\\True Tia $AI$ là tia phân giác của $\\widehat{BAC}$ và $\\widehat{BAI} = %s^{\\circ}$' % half_A,
        'Số đo góc $\\widehat{BAI}$ bằng $%s^{\\circ}$' % ang_A
    ]
    loigiai_vd_1 = ('Vì $I$ là giao điểm ba đường phân giác nên $AI$ là phân giác của $\\widehat{BAC}$, suy ra $\\widehat{BAI} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.' % (ang_A, half_A))

    list_vdc_da_1 = [
        '\\True Nếu $\\Delta ABC$ cân tại $A$ thì $\\widehat{IBC} = %s^{\\circ}$ và $AI$ vuông góc với $BC$' % fmt_num(Fraction(sum_half_BC, 2)),
        'Nếu $\\Delta ABC$ cân tại $A$ thì $\\widehat{IBC} = %s^{\\circ}$' % sum_half_BC
    ]
    loigiai_vdc_1 = ('Nếu $\\Delta ABC$ cân tại $A$ thì $\\widehat{IBC} = \\widehat{ICB} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$, đồng thời phân giác $AI$ cũng là đường trung tuyến ứng với $BC$ và vuông góc với $BC$.' % (sum_half_BC, fmt_num(Fraction(sum_half_BC, 2))))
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

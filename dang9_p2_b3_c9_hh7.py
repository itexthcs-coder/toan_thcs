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

def bt_dang9_p2_b3_c9_hh7(self):
    # a=4, b=9, 2m - 1 => 5 < 2m - 1 < 13 => 3 < m < 7 => m in {4, 5, 6}
    # Variant 2: a=3, b=8, 2m + 1 => 5 < 2m + 1 < 11 => 2 < m < 5 => m in {3, 4} (isosceles at m=?)
    # Keep triples where one integer m makes isosceles and max m gives clear perimeter:
    a, b, k, c, expr, m_vals, m_iso, max_P = random.choice([
        (4, 9, 2, -1, '2m - 1', [4, 5, 6], 5, 4 + 9 + 11),
        (5, 11, 2, 1, '2m + 1', [3, 4, 5, 6, 7], 5, 5 + 11 + 15),
        (3, 7, 2, -1, '2m - 1', [3, 4, 5], 4, 3 + 7 + 9),
    ])
    diff_ab = b - a
    sum_ab = a + b
    m_str = '; '.join(str(v) for v in m_vals)
    c_iso = k * m_iso + c

    noidungcauhoi = ('Cho ba đoạn thẳng có độ dài lần lượt là $%s\\text{ cm}$; $%s\\text{ cm}$ và $(%s)\\text{ cm}$ với $m$ là một số nguyên. Xét tính đúng sai của các khẳng định sau:'
                     % (a, b, expr))

    list_nb_da_1 = [
        '\\True Để ba đoạn thẳng lập thành một tam giác thì $%s < %s < %s$' % (diff_ab, expr, sum_ab),
        'Để ba đoạn thẳng lập thành một tam giác thì $%s \\le %s \\le %s$' % (diff_ab, expr, sum_ab)
    ]
    loigiai_nb_1 = ('Theo bất đẳng thức tam giác, độ dài cạnh thứ ba $(%s)$ phải lớn hơn hiệu $%s - %s = %s$ và nhỏ hơn tổng $%s + %s = %s$.' % (expr, b, a, diff_ab, b, a, sum_ab))

    list_th_da_1 = [
        '\\True Có tất cả $%s$ giá trị nguyên của $m$ thỏa mãn bài toán là $m \\in \\{%s\\}$' % (len(m_vals), m_str),
        'Chỉ có $2$ giá trị nguyên của $m$ thỏa mãn bài toán'
    ]
    loigiai_th_1 = ('Giải $%s < %s < %s$ với $m \\in \\mathbb{Z}$ thu được $m \\in \\{%s\\}$, gồm $%s$ giá trị.' % (diff_ab, expr, sum_ab, m_str, len(m_vals)))

    list_vd_da_1 = [
        '\\True Khi $m = %s$, ba đoạn thẳng lập thành một tam giác cân' % m_iso,
        'Không có giá trị nguyên nào của $m$ để ba đoạn thẳng lập thành một tam giác cân'
    ]
    loigiai_vd_1 = ('Khi $m = %s$, cạnh thứ ba bằng $%s\\text{ cm}$, trùng với cạnh dài $%s\\text{ cm}$ nên tạo thành tam giác cân có ba cạnh $%s; %s; %s\\text{ cm}$.' % (m_iso, c_iso, b, a, b, c_iso))

    list_vdc_da_1 = [
        '\\True Chu vi lớn nhất có thể đạt được trong các giá trị $m$ tìm được là $%s\\text{ cm}$' % max_P,
        'Chu vi lớn nhất có thể đạt được là $%s\\text{ cm}$' % (max_P + 2)
    ]
    loigiai_vdc_1 = ('Chu vi lớn nhất đạt được tại $m = %s$, khi đó cạnh thứ ba dài $%s\\text{ cm}$ và chu vi là $%s\\text{ cm}$.' % (m_vals[-1], k * m_vals[-1] + c, max_P))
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

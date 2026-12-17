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

def bt_dang7_p2_b2_c9_hh7(self):
    # AH = h, AM = 2m - 1, AN = 3m - 4, M giua H va N
    h, m_min = random.choice([(5, 4), (7, 5), (9, 6)])
    am_val = 2 * m_min - 1
    an_val = 3 * m_min - 4
    rhs_am = Fraction(h + 1, 2)

    def fmt_frac_str(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        return fmt_num(Decimal(str(fr.numerator / fr.denominator)))

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH = %s\\text{ cm}$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy hai điểm $M, N$ sao cho $M$ nằm giữa $H$ và $N$. Biết độ dài các đường xiên là $AM = (2m - 1)\\text{ cm}$ và $AN = (3m - 4)\\text{ cm}$ với $m$ là số nguyên. Xét tính đúng sai của các khẳng định sau:'
                     % h)

    list_nb_da_1 = [
        '\\True Để $AM > AH$ thì điều kiện là $m > %s$' % fmt_frac_str(rhs_am),
        'Để $AM > AH$ thì chỉ cần $m \\ge 2$'
    ]
    loigiai_nb_1 = ('Theo quan hệ giữa đường vuông góc và đường xiên, ta cần $AM > AH \\Leftrightarrow 2m - 1 > %s \\Leftrightarrow 2m > %s \\Leftrightarrow m > %s$.' % (h, h + 1, fmt_frac_str(rhs_am)))

    list_th_da_1 = [
        '\\True Vì $M$ nằm giữa $H$ và $N$ nên $AN > AM$, suy ra $m > 3$',
        'Vì $M$ nằm giữa $H$ và $N$ nên $AN < AM$, suy ra $m < 3$'
    ]
    loigiai_th_1 = ('Khi $M$ nằm giữa $H$ và $N$, góc $\\widehat{AMN}$ tù nên $AN > AM \\Leftrightarrow 3m - 4 > 2m - 1 \\Leftrightarrow m > 3$.')

    list_vd_da_1 = [
        '\\True Giá trị nguyên nhỏ nhất của $m$ thỏa mãn bài toán là $m = %s$' % m_min,
        'Giá trị nguyên nhỏ nhất của $m$ thỏa mãn bài toán là $m = %s$' % (m_min - 1)
    ]
    loigiai_vd_1 = ('Kết hợp $m > %s$, $m > 3$ và $m \\in \\mathbb{Z}$, giá trị nguyên nhỏ nhất của $m$ là $m = %s$.' % (fmt_frac_str(rhs_am), m_min))

    list_vdc_da_1 = [
        '\\True Khi $m = %s$ thì khoảng cách từ $A$ đến $d$ nhỏ hơn $\\dfrac{AM + AN}{2}$' % m_min,
        'Khi $m = %s$ thì $AN < AM$' % m_min
    ]
    loigiai_vdc_1 = ('Với $m = %s$, ta có $AM = %s\\text{ cm}$ và $AN = %s\\text{ cm}$, đều lớn hơn $AH = %s\\text{ cm}$, nên $AH < \\dfrac{AM + AN}{2} = %s\\text{ cm}$.' % (m_min, am_val, an_val, h, fmt_num(Decimal(am_val + an_val) / Decimal(2))))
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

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

def bt_dang14_p1_b2_c9_hh7(self):
    # Dạng 14: Tìm giá trị nguyên nhỏ nhất của tham số m biết đường vuông góc AH và đường xiên AM = km + c
    # Choose pairs so km + c > h gives clean m_min
    h, k, c, expr, rhs_str, m_min = random.choice([
        (8, 2, -1, '2m - 1', '4,5', 5),
        (10, 3, -2, '3m - 2', '4', 5),
        (7, 2, 1, '2m + 1', '3', 4),
        (9, 2, -3, '2m - 3', '6', 7),
    ])

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH = %s\\text{ cm}$ ($H \\in d$) và đường xiên $AM = (%s)\\text{ cm}$ ($M \\in d, M \\neq H$). Giá trị nguyên nhỏ nhất của $m$ để tồn tại đoạn thẳng $AM$ thỏa mãn quan hệ đường vuông góc và đường xiên là:'
                     % (h, expr))
    da = '$m = %s$' % m_min
    distractors = [
        '$m = %s$' % (m_min - 1),
        '$m = %s$' % (m_min + 1),
        '$m = %s$' % (m_min - 2)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $AH$ là đường vuông góc và $AM$ là đường xiên kẻ từ $A$ đến $d$ nên ta phải có $AM > AH$, tức là $%s > %s \\Rightarrow m > %s$. Vì $m$ là số nguyên nên giá trị nhỏ nhất của $m$ là $%s$.'
               % (expr, h, rhs_str, m_min))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

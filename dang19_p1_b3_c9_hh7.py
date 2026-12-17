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

def bt_dang19_p1_b3_c9_hh7(self):
    # Dạng 19: Tìm giá trị nguyên của tham số m để ba đoạn thẳng lập thành ba cạnh tam giác
    a, b, k, c, expr, m_good, m_bads = random.choice([
        (3, 8, 2, 1, '2m + 1', 4, [2, 5, 6]),   # 5 < 2m+1 < 11 => 2 < m < 5 => m in {3, 4}
        (4, 9, 2, -1, '2m - 1', 5, [3, 7, 8]),  # 5 < 2m-1 < 13 => 3 < m < 7 => m in {4, 5, 6}
        (2, 7, 3, 1, '3m + 1', 2, [1, 3, 4]),   # 5 < 3m+1 < 9 => 4/3 < m < 8/3 => m = 2
    ])
    diff_ab = b - a
    sum_ab = a + b

    noidungcauhoi = ('Tìm giá trị nguyên của $m$ sao cho ba đoạn thẳng có độ dài $%s\\text{ cm}$; $%s\\text{ cm}$ và $(%s)\\text{ cm}$ là độ dài ba cạnh của một tam giác.' % (a, b, expr))
    da = '$m = %s$' % m_good
    distractors = ['$m = %s$' % mb for mb in m_bads]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Để ba đoạn thẳng là độ dài ba cạnh của một tam giác, độ dài cạnh $(%s)\\text{ cm}$ phải thỏa mãn $%s - %s < %s < %s + %s$, tức là $%s < %s < %s$. Thử các phương án nguyên, chỉ có $m = %s$ (cho cạnh thứ ba là $%s\\text{ cm}$) thỏa mãn $%s < %s < %s$.'
               % (expr, b, a, expr, b, a, diff_ab, expr, sum_ab, m_good, k * m_good + c, diff_ab, k * m_good + c, sum_ab))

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

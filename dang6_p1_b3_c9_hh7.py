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

def bt_dang6_p1_b3_c9_hh7(self):
    # Dạng 6: Nhận biết bộ ba độ dài nào KHÔNG THỂ là độ dài ba cạnh của một tam giác
    bad_pool = [
        (3, 5, 8),
        (2, 4, 7),
        (3, 6, 10),
        (4, 6, 11),
        (Decimal('2.2'), Decimal('3.3'), Decimal('5.5'))
    ]
    b = random.choice(bad_pool)
    good_pool = [(2, 3, 4), (4, 5, 6), (5, 6, 8), (6, 8, 10), (Decimal('3.5'), Decimal('4.2'), Decimal('5.1'))]
    goods = random.sample(good_pool, 3)

    def fmt_triple(t):
        return '$%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$' % (fmt_num(t[0]), fmt_num(t[1]), fmt_num(t[2]))

    da = fmt_triple(b)
    distractors = [fmt_triple(g) for g in goods]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    noidungcauhoi = ('Bộ ba độ dài đoạn thẳng nào sau đây \\textbf{không thể} là độ dài ba cạnh của một tam giác?')
    cmp_sign = '=' if (b[0] + b[1] == b[2]) else '<'
    loigiai = ('Xét bộ ba %s: ta có $%s + %s = %s %s %s$, vi phạm bất đẳng thức tam giác (độ dài lớn nhất phải nhỏ hơn tổng hai độ dài còn lại). Vậy bộ ba này không thể là độ dài ba cạnh của một tam giác.'
               % (da, fmt_num(b[0]), fmt_num(b[1]), fmt_num(b[0] + b[1]), cmp_sign, fmt_num(b[2])))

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

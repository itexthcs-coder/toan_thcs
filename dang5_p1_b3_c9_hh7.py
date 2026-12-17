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

def bt_dang5_p1_b3_c9_hh7(self):
    # Dạng 5: Nhận biết bộ ba độ dài nào là độ dài ba cạnh của một tam giác
    good_pool = [(3, 4, 6), (4, 5, 8), (5, 7, 10), (Decimal('2.5'), Decimal('3.5'), Decimal('4.5'))]
    g = random.choice(good_pool)
    bad_pool = [
        (2, 3, 5),
        (2, 4, 7),
        (3, 6, 10),
        (4, 5, 9),
        (1, 3, 5),
        (Decimal('1.5'), Decimal('2.5'), Decimal('4'))
    ]
    bads = random.sample(bad_pool, 3)

    def fmt_triple(t):
        return '$%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$' % (fmt_num(t[0]), fmt_num(t[1]), fmt_num(t[2]))

    da = fmt_triple(g)
    distractors = [fmt_triple(b) for b in bads]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    noidungcauhoi = ('Bộ ba độ dài đoạn thẳng nào sau đây \\textbf{có thể} là độ dài ba cạnh của một tam giác?')
    loigiai = ('Kiểm tra bộ ba %s: ta có $%s + %s = %s > %s$ (tổng hai độ dài nhỏ hơn lớn hơn độ dài lớn nhất), nên đây là độ dài ba cạnh của một tam giác. Các bộ ba còn lại đều có tổng hai độ dài nhỏ hơn bằng hoặc nhỏ hơn độ dài lớn nhất.'
               % (da, fmt_num(g[0]), fmt_num(g[1]), fmt_num(g[0] + g[1]), fmt_num(g[2])))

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

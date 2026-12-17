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

def bt_dang12_p1_b3_c9_hh7(self):
    # Dạng 12: Đếm số giá trị nguyên của độ dài cạnh thứ ba khi biết hai cạnh
    a, b = random.choice([(3, 7), (4, 9), (5, 8), (6, 11)])
    low = b - a + 1
    high = a + b - 1
    cnt = high - low + 1

    noidungcauhoi = ('Cho $\\Delta MNP$ có $MN = %s\\text{ cm}$ và $MP = %s\\text{ cm}$. Nếu độ dài cạnh $NP$ (tính theo $\\text{cm}$) là một số nguyên thì có bao nhiêu giá trị có thể có của $NP$?' % (a, b))
    da = '$%s$ giá trị' % cnt
    distractors = [
        '$%s$ giá trị' % (cnt + 1),
        '$%s$ giá trị' % (cnt - 1),
        '$%s$ giá trị' % (cnt + 2)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Theo bất đẳng thức tam giác, ta có $%s - %s < NP < %s + %s$, tức là $%s < NP < %s$. Vì $NP$ là số nguyên nên $NP \\in \\{%s; \\dots; %s\\}$, gồm $%s - %s + 1 = %s$ giá trị.'
               % (b, a, b, a, b - a, a + b, low, high, high, low, cnt))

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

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

def bt_dang19_p1_b4_c9_hh7(self):
    am, bn = random.choice([(9, 12), (9, 15), (12, 18)])
    ga = am * 2 // 3
    gb = bn * 2 // 3
    low = abs(gb - ga)
    high = ga + gb
    good_ab = low + 3
    bad1 = low
    bad2 = high
    bad3 = high + 2

    noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $AM = %s\\text{ cm}$ và $BN = %s\\text{ cm}$ cắt nhau tại trọng tâm $G$. Độ dài cạnh $AB$ \\textbf{có thể} bằng giá trị nào sau đây?' % (am, bn))
    da = '$%s\\text{ cm}$' % good_ab
    distractors = [
        '$%s\\text{ cm}$' % bad1,
        '$%s\\text{ cm}$' % bad2,
        '$%s\\text{ cm}$' % bad3
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Ta có $GA = \\dfrac{2}{3}AM = %s\\text{ cm}$ và $GB = \\dfrac{2}{3}BN = %s\\text{ cm}$. Trong $\\Delta GAB$, theo bất đẳng thức tam giác ta phải có $%s - %s < AB < %s + %s$, tức là $%s < AB < %s$. Chỉ có $%s\\text{ cm}$ thỏa mãn.'
               % (ga, gb, gb, ga, gb, ga, low, high, good_ab))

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

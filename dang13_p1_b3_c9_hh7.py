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

def bt_dang13_p1_b3_c9_hh7(self):
    # Dạng 13: Tìm chu vi tam giác cân khi biết độ dài hai cạnh mà chỉ một cạnh có thể làm cạnh bên
    a, b = random.choice([(3, 7), (4, 9), (5, 11), (Decimal('2.5'), Decimal('6.5'))])
    P = 2 * b + a
    P_wrong = 2 * a + b

    noidungcauhoi = ('Một tam giác cân có độ dài hai cạnh là $%s\\text{ cm}$ và $%s\\text{ cm}$. Chu vi của tam giác cân đó bằng bao nhiêu?' % (fmt_num(a), fmt_num(b)))
    da = '$%s\\text{ cm}$' % fmt_num(P)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(P_wrong),
        '$%s\\text{ cm}$' % fmt_num(a + b),
        '$%s\\text{ cm}$' % fmt_num(3 * b)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Nếu hai cạnh bên cùng dài $%s\\text{ cm}$ và cạnh đáy là $%s\\text{ cm}$ thì $%s + %s = %s < %s$, không thỏa mãn bất đẳng thức tam giác. Vậy hai cạnh bên phải cùng bằng $%s\\text{ cm}$ và cạnh đáy bằng $%s\\text{ cm}$ (vì $%s + %s > %s$). Chu vi tam giác cân là $%s + %s + %s = %s\\text{ cm}$.'
               % (fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(a), fmt_num(2 * a), fmt_num(b),
                  fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(b),
                  fmt_num(b), fmt_num(b), fmt_num(a), fmt_num(P)))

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

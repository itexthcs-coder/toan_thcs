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

def bt_dang12_p1_b4_c9_hh7(self):
    k = random.choice([2, 3, 4])
    am = 3 * k
    ga = 2 * k
    w1 = k
    w2 = Fraction(3 * k, 2)
    w3 = 2 * k + 1

    noidungcauhoi = ('Cho $\\Delta ABC$ có đường trung tuyến $AM = %s\\text{ cm}$. Trên đoạn thẳng $AM$ lấy điểm $K$ sao cho $AK$ có độ dài bao nhiêu $\\text{cm}$ thì $K$ là trọng tâm của $\\Delta ABC$?' % am)
    da = '$AK = %s\\text{ cm}$' % ga
    distractors = [
        '$AK = %s\\text{ cm}$' % w1,
        '$AK = %s\\text{ cm}$' % fmt_num(Decimal(str(float(w2))) if w2.denominator == 2 else w2),
        '$AK = %s\\text{ cm}$' % w3
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Để $K$ là trọng tâm của $\\Delta ABC$ thì $K$ phải nằm trên đường trung tuyến $AM$ và cách đỉnh $A$ một khoảng bằng $\\dfrac{2}{3}AM$, tức là $AK = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.' % (am, ga))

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

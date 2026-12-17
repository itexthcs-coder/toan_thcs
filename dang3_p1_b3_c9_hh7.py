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

def bt_dang3_p1_b3_c9_hh7(self):
    # Dạng 3: Nhận biết bất đẳng thức kép b - c < a < b + c với ba cạnh tam giác
    a, b, c = random.choice([('a', 'b', 'c'), ('x', 'y', 'z'), ('m', 'n', 'p')])
    noidungcauhoi = ('Nếu kí hiệu $%s, %s, %s$ là độ dài ba cạnh của một tam giác (giả sử $%s \\ge %s$), hệ thức nào sau đây đúng?' % (a, b, c, b, c))
    da = '$%s - %s < %s < %s + %s$' % (b, c, a, b, c)
    distractors = [
        '$%s + %s < %s < %s - %s$' % (b, c, a, b, c),
        '$%s - %s \\le %s \\le %s + %s$' % (b, c, a, b, c),
        '$%s - %s > %s > %s + %s$' % (b, c, a, b, c)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)
    loigiai = ('Trong một tam giác, độ dài một cạnh bất kì luôn lớn hơn hiệu và nhỏ hơn tổng độ dài hai cạnh còn lại, nên với $%s \\ge %s$ ta có $%s - %s < %s < %s + %s$.' % (b, c, b, c, a, b, c))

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

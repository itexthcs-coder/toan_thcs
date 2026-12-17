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

def bt_dang14_p1_b3_c9_hh7(self):
    # Dạng 14: Tìm độ dài nguyên duy nhất của cạnh thứ ba khi một cạnh bằng 1 cm (Bài 9.11a SGK)
    b = random.choice([5, 6, 7, 8, 9])
    ca = b

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = 1\\text{ cm}$ và $BC = %s\\text{ cm}$. Biết độ dài cạnh $CA$ (tính theo $\\text{cm}$) là một số nguyên, độ dài cạnh $CA$ bằng:' % b)
    da = '$%s\\text{ cm}$' % ca
    distractors = [
        '$%s\\text{ cm}$' % (ca - 1),
        '$%s\\text{ cm}$' % (ca + 1),
        '$%s\\text{ cm}$' % (ca - 2)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Theo bất đẳng thức tam giác trong $\\Delta ABC$, ta có $BC - AB < CA < BC + AB$, tức là $%s - 1 < CA < %s + 1$, hay $%s < CA < %s$. Vì $CA$ là số nguyên nên $CA = %s\\text{ cm}$.'
               % (b, b, b - 1, b + 1, ca))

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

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

def bt_dang2_p1_b3_c9_hh7(self):
    # Dạng 2: Nhận biết hệ thức đúng của bất đẳng thức tam giác đối với một cạnh cụ thể
    A, B, C = random.choice([('A', 'B', 'C'), ('M', 'N', 'P'), ('D', 'E', 'F')])
    side_ask = random.choice([(A + B, A + C, B + C), (B + C, A + B, A + C), (A + C, A + B, B + C)])
    s1, s2, s3 = side_ask

    noidungcauhoi = ('Cho $\\Delta %s%s%s$. Hệ thức nào sau đây là \\textbf{đúng} theo bất đẳng thức tam giác?' % (A, B, C))
    da = '$%s < %s + %s$' % (s1, s2, s3)
    distractors = [
        '$%s > %s + %s$' % (s1, s2, s3),
        '$%s = %s + %s$' % (s1, s2, s3),
        '$%s \\ge %s + %s$' % (s1, s2, s3)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)
    loigiai = ('Trong $\\Delta %s%s%s$, độ dài cạnh $%s$ luôn nhỏ hơn tổng độ dài hai cạnh còn lại nên $%s < %s + %s$.' % (A, B, C, s1, s1, s2, s3))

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

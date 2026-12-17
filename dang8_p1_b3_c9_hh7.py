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

def bt_dang8_p1_b3_c9_hh7(self):
    # Dạng 8: Tìm độ dài không thể là cạnh thứ ba khi biết hai cạnh
    a, b = random.choice([(4, 9), (5, 12), (6, 10), (Decimal('4.2'), Decimal('7.8'))])
    diff_ab = b - a
    sum_ab = a + b
    bad_c = random.choice([diff_ab, sum_ab, sum_ab + 1])
    g1 = diff_ab + 1
    g2 = diff_ab + 2
    g3 = sum_ab - 1

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Độ dài cạnh $BC$ \\textbf{không thể} nhận giá trị nào dưới đây?' % (fmt_num(a), fmt_num(b)))
    da = '$%s\\text{ cm}$' % fmt_num(bad_c)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(g1),
        '$%s\\text{ cm}$' % fmt_num(g2),
        '$%s\\text{ cm}$' % fmt_num(g3)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Theo bất đẳng thức tam giác, $%s - %s < BC < %s + %s$, hay $%s < BC < %s$. Giá trị $%s\\text{ cm}$ không nằm trong khoảng này nên không thể là độ dài cạnh $BC$.'
               % (fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(diff_ab), fmt_num(sum_ab), fmt_num(bad_c)))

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

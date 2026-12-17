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

def bt_dang11_p1_b3_c9_hh7(self):
    # Dạng 11: Tìm khoảng giá trị của cạnh thứ ba dạng số thập phân
    a, b = random.choice([
        (Decimal('2.4'), Decimal('5.7')),
        (Decimal('3.6'), Decimal('7.2')),
        (Decimal('4.5'), Decimal('8.3')),
        (Decimal('1.8'), Decimal('6.4')),
    ])
    diff_ab = b - a
    sum_ab = a + b

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Khi đó độ dài $x$ (theo $\\text{cm}$) của cạnh $BC$ phải thỏa mãn điều kiện nào sau đây?' % (fmt_num(a), fmt_num(b)))
    da = '$%s < x < %s$' % (fmt_num(diff_ab), fmt_num(sum_ab))
    distractors = [
        '$%s \\le x \\le %s$' % (fmt_num(diff_ab), fmt_num(sum_ab)),
        '$%s < x < %s$' % (fmt_num(a), fmt_num(b)),
        '$0 < x < %s$' % fmt_num(sum_ab)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Áp dụng nhận xét về bất đẳng thức tam giác cho $\\Delta ABC$, ta có $AC - AB < BC < AC + AB$, tức là $%s - %s < x < %s + %s$, hay $%s < x < %s$.'
               % (fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(diff_ab), fmt_num(sum_ab)))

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

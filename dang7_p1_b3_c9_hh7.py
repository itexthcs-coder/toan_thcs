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

def bt_dang7_p1_b3_c9_hh7(self):
    # Dạng 7: Tìm độ dài hợp lệ cho cạnh thứ ba khi biết độ dài hai cạnh
    a, b = random.choice([(3, 7), (4, 9), (5, 11), (Decimal('3.5'), Decimal('6.5'))])
    diff_ab = b - a
    sum_ab = a + b
    good_c = diff_ab + 2
    bad1 = diff_ab
    bad2 = sum_ab
    bad3 = sum_ab + 2

    noidungcauhoi = ('Cho một tam giác có độ dài hai cạnh là $%s\\text{ cm}$ và $%s\\text{ cm}$. Độ dài cạnh thứ ba \\textbf{có thể} là giá trị nào sau đây?' % (fmt_num(a), fmt_num(b)))
    da = '$%s\\text{ cm}$' % fmt_num(good_c)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(bad1),
        '$%s\\text{ cm}$' % fmt_num(bad2),
        '$%s\\text{ cm}$' % fmt_num(bad3)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Gọi $c$ là độ dài cạnh thứ ba ($c > 0$). Theo bất đẳng thức tam giác, ta có $%s - %s < c < %s + %s$, tức là $%s < c < %s$. Trong các phương án trên, chỉ có $%s\\text{ cm}$ thỏa mãn.'
               % (fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(diff_ab), fmt_num(sum_ab), fmt_num(good_c)))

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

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

def bt_dang1_p3_b3_c9_hh7(self):
    a, b = random.choice([
        (Decimal('3.2'), Decimal('6.5')),
        (Decimal('4.4'), Decimal('7.8')),
        (Decimal('2.6'), Decimal('5.9')),
        (Decimal('5.3'), Decimal('8.6')),
    ])
    diff_ab = b - a
    sum_ab = a + b
    c_min = int(diff_ab) + 1
    c_max = int(sum_ab)
    ans = c_min + c_max
    kq_str = str(ans)

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Biết độ dài cạnh $BC$ (tính theo $\\text{cm}$) là một số nguyên. Tính tổng của giá trị lớn nhất và giá trị nhỏ nhất mà độ dài cạnh $BC$ có thể nhận được.'
                     % (fmt_num(a), fmt_num(b)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$: $%s - %s < BC < %s + %s$, tức là $%s < BC < %s$.\\\\\n'
               'Vì $BC \\in \\mathbb{Z}$ nên giá trị nhỏ nhất của $BC$ là $%s\\text{ cm}$ và giá trị lớn nhất là $%s\\text{ cm}$.\\\\\n'
               'Tổng hai giá trị đó là $%s + %s = %s$.'
               % (fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(diff_ab), fmt_num(sum_ab), c_min, c_max, c_min, c_max, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

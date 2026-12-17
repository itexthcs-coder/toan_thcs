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

def bt_dang14_p3_b3_c9_hh7(self):
    # a, b, mod, valid_c_min -> perimeter
    a, b, mod_n = random.choice([(4, 7, 3), (5, 8, 3), (4, 9, 5), (6, 11, 5)])
    diff_ab = b - a
    sum_ab = a + b
    c_cands = [c for c in range(diff_ab + 1, sum_ab) if (a + b + c) % mod_n == 0]
    c_min = c_cands[0]
    P_min = a + b + c_min
    kq_str = str(P_min)

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$, độ dài cạnh $BC$ (tính theo $\\text{cm}$) là một số nguyên. Tìm chu vi nhỏ nhất có thể của $\\Delta ABC$ (theo đơn vị $\\text{cm}$) sao cho chu vi đó chia hết cho $%s$.'
                     % (a, b, mod_n))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Theo bất đẳng thức tam giác: $%s - %s < BC < %s + %s$, tức là $%s < BC < %s$.\\\\\n'
               'Vì $BC \\in \\mathbb{Z}$ và chu vi $%s + %s + BC = %s + BC$ chia hết cho $%s$, giá trị nguyên nhỏ nhất thỏa mãn của $BC$ là $%s\\text{ cm}$.\\\\\n'
               'Khi đó chu vi nhỏ nhất của tam giác là $%s + %s = %s\\text{ cm}$.'
               % (b, a, b, a, diff_ab, sum_ab, a, b, sum_ab, mod_n, c_min, sum_ab, c_min, P_min))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

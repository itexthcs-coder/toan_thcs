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

def bt_dang9_p3_b3_c9_hh7(self):
    ab, ac = random.choice([
        (Decimal('3.2'), Decimal('8.6')),   # (5.4)/2 = 2.7 < AM < 11.8/2 = 5.9 -> {3, 4, 5} (3)
        (Decimal('2.4'), Decimal('9.6')),   # 3.6 < AM < 6.0 -> {4, 5} (2)
        (Decimal('3.6'), Decimal('10.8')),  # 3.6 < AM < 7.2 -> {4, 5, 6, 7} (4)
        (Decimal('4.2'), Decimal('11.4')),  # 3.6 < AM < 7.8 -> {4, 5, 6, 7} (4)
    ])
    low_d = (ac - ab) / Decimal(2)
    high_d = (ac + ab) / Decimal(2)
    low_i = int(low_d) + 1
    high_i = int(high_d) - 1 if high_d == int(high_d) else int(high_d)
    cnt = high_i - low_i + 1
    kq_str = str(cnt)

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và đường trung tuyến $AM$ ($M$ là trung điểm $BC$). Nếu độ dài trung tuyến $AM$ (tính theo $\\text{cm}$) là một số nguyên thì có bao nhiêu giá trị có thể có của $AM$?'
                     % (fmt_num(ab), fmt_num(ac)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MD = MA$. Khi đó $\\Delta ABM = \\Delta DCM$ (c.g.c) $\\Rightarrow CD = AB = %s\\text{ cm}$.\\\\\n'
               'Trong $\\Delta ACD$, theo bất đẳng thức tam giác ta có $AC - CD < AD < AC + CD$, hay $%s < 2AM < %s \\Rightarrow %s < AM < %s$.\\\\\n'
               'Vì $AM \\in \\mathbb{Z}$ nên $AM \\in \\{%s; \\dots; %s\\}$, gồm $%s$ giá trị.'
               % (fmt_num(ab), fmt_num(ac - ab), fmt_num(ac + ab), fmt_num(low_d), fmt_num(high_d), low_i, high_i, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

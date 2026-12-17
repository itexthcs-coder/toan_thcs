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

def bt_dang2_p3_b3_c9_hh7(self):
    a, b = random.choice([
        (Decimal('1.3'), Decimal('2.9')),
        (Decimal('1.4'), Decimal('3.2')),
        (Decimal('1.8'), Decimal('3.8')),
        (Decimal('1.5'), Decimal('3.4')),
    ])
    P = 2 * b + a
    kq_str = fmt_num(P)

    noidungcauhoi = ('Một tam giác cân có độ dài hai cạnh bằng $%s\\text{ cm}$ và $%s\\text{ cm}$. Tính chu vi của tam giác cân đó (theo đơn vị $\\text{cm}$).'
                     % (fmt_num(a), fmt_num(b)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Nếu cạnh bên bằng $%s\\text{ cm}$ và cạnh đáy bằng $%s\\text{ cm}$ thì $%s + %s = %s < %s$ (không thỏa mãn bất đẳng thức tam giác).\\\\\n'
               'Do đó cạnh bên bắt buộc bằng $%s\\text{ cm}$ và cạnh đáy bằng $%s\\text{ cm}$.\\\\\n'
               'Chu vi tam giác cân là $%s + %s + %s = %s\\text{ cm}$.'
               % (fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(a), fmt_num(2 * a), fmt_num(b),
                  fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(b), fmt_num(a), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang3_p3_b3_c9_hh7(self):
    a, b = random.choice([
        (Decimal('3.5'), Decimal('5.2')),
        (Decimal('4.1'), Decimal('6.4')),
        (Decimal('3.8'), Decimal('5.7')),
        (Decimal('4.3'), Decimal('6.2')),
    ])
    p1 = 2 * a + b
    p2 = 2 * b + a
    diff = p2 - p1
    kq_str = fmt_num(diff)

    noidungcauhoi = ('Một tam giác cân có độ dài hai cạnh bằng $%s\\text{ cm}$ và $%s\\text{ cm}$. Tìm hiệu giữa chu vi lớn hơn và chu vi nhỏ hơn có thể có của tam giác cân đó (theo đơn vị $\\text{cm}$).'
                     % (fmt_num(a), fmt_num(b)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $%s + %s = %s > %s$ nên cả hai cạnh đều có thể làm cạnh bên:\\\\\\\\\n'
               '- Nếu cạnh bên là $%s\\text{ cm}$ thì chu vi là $2 \\cdot %s + %s = %s\\text{ cm}$.\\\\\n'
               '- Nếu cạnh bên là $%s\\text{ cm}$ thì chu vi là $2 \\cdot %s + %s = %s\\text{ cm}$.\\\\\n'
               'Hiệu giữa hai chu vi bằng $%s - %s = %s\\text{ cm}$.'
               % (fmt_num(a), fmt_num(a), fmt_num(2 * a), fmt_num(b),
                  fmt_num(a), fmt_num(a), fmt_num(b), fmt_num(p1),
                  fmt_num(b), fmt_num(b), fmt_num(a), fmt_num(p2),
                  fmt_num(p2), fmt_num(p1), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

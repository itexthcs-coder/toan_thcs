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

def bt_dang10_p3_b2_c9_hh7(self):
    # Dạng 10: Tìm giá trị nguyên lớn nhất của tổng hai đường cao BD + CE khi biết AB và AC
    ab, ac = random.choice([
        (Decimal('3.4'), Decimal('4.5')),
        (Decimal('3.8'), Decimal('4.9')),
        (Decimal('4.2'), Decimal('5.3')),
        (Decimal('2.9'), Decimal('3.7')),
    ])
    tot = ab + ac
    ans = int(tot)
    kq_str = str(ans)

    noidungcauhoi = ('Cho tam giác nhọn $ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Gọi $BD$ và $CE$ lần lượt là các đường cao hạ từ $B$ xuống $AC$ và từ $C$ xuống $AB$. Nếu tổng $BD + CE$ (tính theo $\\text{cm}$) là một số nguyên thì giá trị lớn nhất có thể của tổng đó bằng bao nhiêu?'
                     % (fmt_num(ab), fmt_num(ac)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta ABD$ vuông tại $D$, đường vuông góc $BD$ nhỏ hơn đường xiên $AB$, suy ra $BD < %s\\text{ cm}$.\\\\\n'
               'Trong $\\Delta ACE$ vuông tại $E$, đường vuông góc $CE$ nhỏ hơn đường xiên $AC$, suy ra $CE < %s\\text{ cm}$.\\\\\n'
               'Cộng vế theo vế hai bất đẳng thức trên ta được $BD + CE < %s + %s = %s\\text{ cm}$.\\\\\n'
               'Vì $BD + CE$ là số nguyên nên giá trị lớn nhất có thể của $BD + CE$ là $%s$.'
               % (fmt_num(ab), fmt_num(ac), fmt_num(ab), fmt_num(ac), fmt_num(tot), ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

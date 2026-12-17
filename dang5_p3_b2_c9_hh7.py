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

def bt_dang5_p3_b2_c9_hh7(self):
    # Dạng 5: Tính khoảng cách từ một đỉnh đến cạnh trong hình chữ nhật qua chu vi và hiệu hai khoảng cách
    ab, bc = random.choice([
        (Decimal('3.2'), Decimal('4.8')),
        (Decimal('2.6'), Decimal('4.2')),
        (Decimal('3.4'), Decimal('5.2')),
        (Decimal('2.8'), Decimal('4.6')),
    ])
    P = 2 * (ab + bc)
    diff = bc - ab
    kq_str = fmt_num(ab)

    noidungcauhoi = ('Cho hình chữ nhật $ABCD$ có chu vi bằng $%s\\text{ cm}$. Biết khoảng cách từ đỉnh $C$ đến đường thẳng $AB$ lớn hơn khoảng cách từ đỉnh $D$ đến đường thẳng $BC$ là $%s\\text{ cm}$. Tính khoảng cách từ đỉnh $A$ đến đường thẳng $BC$ (theo đơn vị $\\text{cm}$).'
                     % (fmt_num(P), fmt_num(diff)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong hình chữ nhật $ABCD$, khoảng cách từ $C$ đến $AB$ là $CB = BC$; khoảng cách từ $D$ đến $BC$ là $DC = AB$; và khoảng cách từ $A$ đến $BC$ là $AB$.\\\\\n'
               'Nửa chu vi hình chữ nhật là $AB + BC = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\\n'
               'Theo bài ra $BC - AB = %s\\text{ cm}$, nên khoảng cách từ $A$ đến $BC$ là:\\\\\\\\\n'
               '$AB = \\dfrac{%s - %s}{2} = %s\\text{ cm}$.'
               % (fmt_num(P), fmt_num(ab + bc), fmt_num(diff), fmt_num(ab + bc), fmt_num(diff), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

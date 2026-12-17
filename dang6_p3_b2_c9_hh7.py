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

def bt_dang6_p3_b2_c9_hh7(self):
    # Dạng 6: Tính độ dài cạnh hình vuông khi biết tổng khoảng cách từ đỉnh đối diện đến hai cạnh góc vuông
    a = random.choice([Decimal('3.7'), Decimal('4.6'), Decimal('5.8'), Decimal('6.4')])
    S = 2 * a
    kq_str = fmt_num(a)

    noidungcauhoi = ('Cho hình vuông $ABCD$. Biết tổng khoảng cách từ đỉnh $C$ đến hai đường thẳng $AB$ và $AD$ bằng $%s\\text{ cm}$. Tính khoảng cách từ đỉnh $B$ đến đường thẳng $CD$ (theo đơn vị $\\text{cm}$).'
                     % fmt_num(S))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $ABCD$ là hình vuông nên $CB \\perp AB$ tại $B$ và $CD \\perp AD$ tại $D$.\\\\\n'
               'Do đó khoảng cách từ $C$ đến $AB$ là $CB$ và khoảng cách từ $C$ đến $AD$ là $CD$, với $CB = CD$.\\\\\n'
               'Ta có $CB + CD = %s \\Rightarrow 2 \\cdot CB = %s \\Rightarrow CB = %s\\text{ cm}$.\\\\\n'
               'Mà $BC \\perp CD$ tại $C$ nên khoảng cách từ đỉnh $B$ đến đường thẳng $CD$ chính là $BC = %s\\text{ cm}$.'
               % (fmt_num(S), fmt_num(S), kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

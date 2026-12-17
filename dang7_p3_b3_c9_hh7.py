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

def bt_dang7_p3_b3_c9_hh7(self):
    # AB = a, BC = b (a < b). Angle B largest => AC > b; also AC < a + b => b < AC < a + b -> a - 1 values!
    a, b = random.choice([(4, 7), (5, 8), (6, 9), (7, 11)])
    vals = list(range(b + 1, a + b))
    cnt = len(vals)
    kq_str = str(cnt)
    v_str = '; '.join(str(v) for v in vals)

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $\\widehat{B}$ là góc lớn nhất của tam giác. Biết độ dài cạnh $AC$ (tính theo $\\text{cm}$) là một số nguyên, hỏi có bao nhiêu giá trị có thể có của độ dài cạnh $AC$?'
                     % (a, b))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $\\widehat{B}$ là góc lớn nhất của $\\Delta ABC$ nên cạnh đối diện $AC$ là cạnh lớn nhất, suy ra $AC > BC = %s\\text{ cm}$.\\\\\n'
               'Mặt khác theo bất đẳng thức tam giác, $AC < AB + BC = %s + %s = %s\\text{ cm}$.\\\\\n'
               'Do đó $%s < AC < %s$. Vì $AC \\in \\mathbb{Z}$ nên $AC \\in \\{%s\\}$, gồm $%s$ giá trị.'
               % (b, a, b, a + b, b, a + b, v_str, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

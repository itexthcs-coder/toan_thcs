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

def bt_dang6_p3_b3_c9_hh7(self):
    a, b, k, c, expr, m_vals = random.choice([
        (4, 9, 2, -1, '2m - 1', [4, 5, 6]),
        (3, 8, 2, 1, '2m + 1', [3, 4]),
        (5, 11, 2, 1, '2m + 1', [3, 4, 5, 6, 7]),
        (4, 10, 3, -1, '3m - 1', [3, 4]),
    ])
    ans = sum(m_vals)
    kq_str = str(ans)
    m_str = '; '.join(str(v) for v in m_vals)

    noidungcauhoi = ('Tìm tổng tất cả các giá trị nguyên của $m$ sao cho ba đoạn thẳng có độ dài $%s\\text{ cm}$; $%s\\text{ cm}$ và $(%s)\\text{ cm}$ là độ dài ba cạnh của một tam giác.'
                     % (a, b, expr))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Theo bất đẳng thức tam giác, cạnh thứ ba phải thỏa mãn $%s - %s < %s < %s + %s$, tức là $%s < %s < %s$.\\\\\n'
               'Vì $m \\in \\mathbb{Z}$ nên các giá trị thỏa mãn là $m \\in \\{%s\\}$.\\\\\n'
               'Tổng các giá trị nguyên của $m$ là $%s$.'
               % (b, a, expr, b, a, b - a, expr, a + b, m_str, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

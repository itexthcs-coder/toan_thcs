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

def bt_dang17_p3_b3_c9_hh7(self):
    a, b = random.choice([(4, 7), (5, 9), (6, 11), (7, 10)])
    vals = list(range(b + 1, a + b))
    cnt = len(vals)
    kq_str = str(cnt)
    v_str = '; '.join(str(v) for v in vals)

    noidungcauhoi = ('Bạn An có hai thanh tre dài $%s\\text{ dm}$ và $%s\\text{ dm}$, muốn chọn một thanh tre thứ ba có độ dài nguyên (tính theo $\\text{dm}$) để ghép thành khung diều hình tam giác sao cho thanh thứ ba là thanh dài nhất hẳn trong ba thanh. Hỏi bạn An có bao nhiêu cách chọn độ dài cho thanh tre thứ ba?'
                     % (a, b))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Gọi $c$ là độ dài thanh tre thứ ba ($c \\in \\mathbb{Z}$). Vì $c$ là thanh dài nhất hẳn nên $c > %s\\text{ dm}$.\\\\\n'
               'Mặt khác theo bất đẳng thức tam giác, $c < %s + %s = %s\\text{ dm}$.\\\\\n'
               'Do đó $%s < c < %s$, suy ra $c \\in \\{%s\\}$, gồm $%s$ cách chọn.'
               % (b, a, b, a + b, b, a + b, v_str, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

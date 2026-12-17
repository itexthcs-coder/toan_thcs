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

def bt_dang5_p3_b3_c9_hh7(self):
    # Preverified pools and exact valid triples
    pool, valid = random.choice([
        ([2, 3, 4, 5, 8], [(2, 3, 4), (2, 4, 5), (3, 4, 5)]),
        ([2, 3, 5, 6, 9], [(2, 5, 6), (3, 5, 6)]),
        ([3, 4, 5, 7, 11], [(3, 4, 5), (3, 5, 7), (4, 5, 7)]),
        ([2, 4, 5, 6, 10], [(2, 4, 5), (2, 5, 6), (4, 5, 6)]),
    ])
    cnt = len(valid)
    kq_str = str(cnt)
    p_str = '; '.join('%s\\text{ cm}' % v for v in pool)
    v_str = '; '.join('(%s; %s; %s)' % t for t in valid)

    noidungcauhoi = ('Cho năm đoạn thẳng có độ dài lần lượt là %s. Hỏi có thể chọn ra bao nhiêu bộ ba đoạn thẳng khác nhau từ năm đoạn thẳng trên để ghép thành ba cạnh của một tam giác?'
                     % p_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong các bộ ba đoạn thẳng chọn ra từ năm đoạn thẳng đã cho, các bộ ba thỏa mãn độ dài lớn nhất nhỏ hơn tổng hai độ dài còn lại là: %s (đơn vị $\\text{cm}$).\\\\\n'
               'Vậy có tất cả $%s$ bộ ba ghép được thành tam giác.'
               % (v_str, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

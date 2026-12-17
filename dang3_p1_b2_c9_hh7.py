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

def bt_dang3_p1_b2_c9_hh7(self):
    # Dạng 3: Khoảng cách từ điểm đến đường thẳng (nằm ngoài hoặc nằm trên đường thẳng)
    case = random.choice(['on_line', 'outside_len'])
    A, H, M, d = random.choice([('A', 'H', 'M', 'd'), ('B', 'K', 'N', 'm'), ('C', 'I', 'P', 'a')])
    if case == 'on_line':
        noidungcauhoi = ('Khi điểm $%s$ nằm trên đường thẳng $%s$ thì khoảng cách từ điểm $%s$ đến đường thẳng $%s$ bằng bao nhiêu?' % (A, d, A, d))
        da = '$0$'
        distractors = ['$1$', 'độ dài đoạn thẳng $%s%s$ với $%s \\in %s$ bất kì' % (A, M, M, d), 'không xác định được']
        loigiai = ('Theo chú ý trong bài học: Khi điểm $%s$ nằm trên đường thẳng $%s$, người ta coi khoảng cách từ điểm $%s$ đến đường thẳng $%s$ bằng $0$.' % (A, d, A, d))
    else:
        h_val = random.choice([Decimal('3.5'), Decimal('4.2'), Decimal('5'), Decimal('6.4')])
        m_val = h_val + Decimal('1.8')
        noidungcauhoi = ('Từ điểm $%s$ nằm ngoài đường thẳng $%s$, kẻ đường vuông góc $%s%s = %s\\text{ cm}$ ($%s \\in %s$) và đường xiên $%s%s = %s\\text{ cm}$ ($%s \\in %s$). Khoảng cách từ điểm $%s$ đến đường thẳng $%s$ bằng bao nhiêu?'
                         % (A, d, A, H, fmt_num(h_val), H, d, A, M, fmt_num(m_val), M, d, A, d))
        da = '$%s\\text{ cm}$' % fmt_num(h_val)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(m_val),
            '$0\\text{ cm}$',
            '$%s\\text{ cm}$' % fmt_num(h_val + m_val)
        ]
        loigiai = ('Độ dài đoạn vuông góc $%s%s$ được gọi là khoảng cách từ điểm $%s$ đến đường thẳng $%s$. Vì $%s%s = %s\\text{ cm}$ nên khoảng cách cần tìm là $%s\\text{ cm}$.'
                   % (A, H, A, d, A, H, fmt_num(h_val), fmt_num(h_val)))

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

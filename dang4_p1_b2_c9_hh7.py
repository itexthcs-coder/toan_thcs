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

def bt_dang4_p1_b2_c9_hh7(self):
    # Dạng 4: Chỉ ra đường vuông góc hoặc đường xiên trong tam giác vuông có thêm điểm trên cạnh
    A, B, C, M = random.choice([('A', 'B', 'C', 'M'), ('M', 'N', 'P', 'K'), ('D', 'E', 'F', 'I')])
    ask = random.choice(['perp_from_B', 'slant_from_B'])
    if ask == 'perp_from_B':
        noidungcauhoi = ('Cho $\\Delta %s%s%s$ vuông tại $%s$, lấy điểm $%s$ nằm giữa $%s$ và $%s$. Đường vuông góc kẻ từ điểm $%s$ đến đường thẳng $%s%s$ là:'
                         % (A, B, C, A, M, A, C, B, A, C))
        da = 'Đoạn thẳng $%s%s$' % (B, A)
        distractors = ['Đoạn thẳng $%s%s$' % (B, M), 'Đoạn thẳng $%s%s$' % (B, C), 'Đoạn thẳng $%s%s$' % (A, M)]
        loigiai = ('Vì $\\Delta %s%s%s$ vuông tại $%s$ nên $%s%s \\perp %s%s$ tại $%s$. Do đó đoạn thẳng $%s%s$ là đường vuông góc kẻ từ $%s$ đến đường thẳng $%s%s$.'
                   % (A, B, C, A, B, A, A, C, A, B, A, B, A, C))
    else:
        noidungcauhoi = ('Cho $\\Delta %s%s%s$ vuông tại $%s$, lấy điểm $%s$ nằm giữa $%s$ và $%s$. Các đường xiên kẻ từ điểm $%s$ đến đường thẳng $%s%s$ trong hình là:'
                         % (A, B, C, A, M, A, C, B, A, C))
        da = '$%s%s$ và $%s%s$' % (B, M, B, C)
        distractors = [
            '$%s%s$ và $%s%s$' % (B, A, B, M),
            '$%s%s$ và $%s%s$' % (B, A, B, C),
            '$%s%s$ và $%s%s$' % (A, M, M, C)
        ]
        loigiai = ('Vì $%s%s \\perp %s%s$ tại $%s$, còn hai điểm $%s, %s$ cùng thuộc đường thẳng $%s%s$ và đều khác $%s$ nên các đường xiên kẻ từ $%s$ đến $%s%s$ là $%s%s$ và $%s%s$.'
                   % (B, A, A, C, A, M, C, A, C, A, B, A, C, B, M, B, C))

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

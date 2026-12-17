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

def bt_dang1_p1_b4_c9_hh7(self):
    A, B, C, M = random.choice([('A', 'B', 'C', 'M'), ('M', 'N', 'P', 'K'), ('D', 'E', 'F', 'I')])
    ask = random.choice(['def', 'count'])
    if ask == 'def':
        noidungcauhoi = ('Trong $\\Delta %s%s%s$, đoạn thẳng nối đỉnh $%s$ với trung điểm $%s$ của cạnh $%s%s$ được gọi là:' % (A, B, C, A, M, B, C))
        da = 'đường trung tuyến xuất phát từ đỉnh $%s$' % A
        distractors = [
            'đường phân giác xuất phát từ đỉnh $%s$' % A,
            'đường cao hạ từ đỉnh $%s$' % A,
            'đường trung bình của $\\Delta %s%s%s$' % (A, B, C)
        ]
        loigiai = ('Đoạn thẳng $%s%s$ nối đỉnh $%s$ của $\\Delta %s%s%s$ với trung điểm $%s$ của cạnh đối diện $%s%s$ gọi là đường trung tuyến (xuất phát từ đỉnh $%s$ hoặc ứng với cạnh $%s%s$).'
                   % (A, M, A, A, B, C, M, B, C, A, B, C))
    else:
        noidungcauhoi = ('Mỗi tam giác %s%s%s có bao nhiêu đường trung tuyến?' % (A, B, C))
        da = '$3$ đường trung tuyến'
        distractors = ['$1$ đường trung tuyến', '$2$ đường trung tuyến', 'Vô số đường trung tuyến']
        loigiai = ('Vì mỗi tam giác có $3$ đỉnh và $3$ cạnh đối diện tương ứng (mỗi cạnh có một trung điểm duy nhất) nên mỗi tam giác có $3$ đường trung tuyến.')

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

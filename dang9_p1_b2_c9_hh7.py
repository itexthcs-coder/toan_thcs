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

def bt_dang9_p1_b2_c9_hh7(self):
    # Dạng 9: So sánh đoạn thẳng trong tam giác vuông khi lấy một điểm nằm trên một cạnh góc vuông
    A, B, C, M = random.choice([('A', 'B', 'C', 'M'), ('D', 'E', 'F', 'K'), ('O', 'X', 'Y', 'Z')])
    side_choice = random.choice(['on_AC', 'on_AB'])
    if side_choice == 'on_AC':
        noidungcauhoi = ('Cho $\\Delta %s%s%s$ vuông tại $%s$. Lấy điểm $%s$ nằm giữa $%s$ và $%s$. Khẳng định nào sau đây đúng?'
                         % (A, B, C, A, M, A, C))
        da = '$%s%s < %s%s$' % (A, B, B, M)
        distractors = [
            '$%s%s > %s%s$' % (A, B, B, M),
            '$%s%s = %s%s$' % (A, B, B, M),
            '$%s%s > %s%s$' % (B, M, B, C)
        ]
        loigiai = ('Vì $%s%s \\perp %s%s$ tại $%s$ và điểm $%s$ nằm giữa $%s, %s$ (nên $%s \\neq %s$), $%s%s$ là đường vuông góc và $%s%s$ là đường xiên kẻ từ $%s$ đến đường thẳng $%s%s$. Do đó $%s%s < %s%s$.'
                   % (B, A, A, C, A, M, A, C, M, A, B, A, B, M, B, A, C, A, B, B, M))
    else:
        noidungcauhoi = ('Cho $\\Delta %s%s%s$ vuông tại $%s$. Lấy điểm $%s$ nằm giữa $%s$ và $%s$. Khẳng định nào sau đây đúng?'
                         % (A, B, C, A, M, A, B))
        da = '$%s%s < %s%s$' % (A, C, C, M)
        distractors = [
            '$%s%s > %s%s$' % (A, C, C, M),
            '$%s%s = %s%s$' % (A, C, C, M),
            '$%s%s > %s%s$' % (C, M, B, C)
        ]
        loigiai = ('Vì $%s%s \\perp %s%s$ tại $%s$ và điểm $%s$ nằm giữa $%s, %s$ (nên $%s \\neq %s$), $%s%s$ là đường vuông góc và $%s%s$ là đường xiên kẻ từ $%s$ đến đường thẳng $%s%s$. Do đó $%s%s < %s%s$.'
                   % (C, A, A, B, A, M, A, B, M, A, C, A, C, M, C, A, B, A, C, C, M))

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

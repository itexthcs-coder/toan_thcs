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

def bt_dang7_p1_b2_c9_hh7(self):
    # Dạng 7: Số lượng đường vuông góc và đường xiên kẻ từ một điểm ngoài đường thẳng
    A, d = random.choice([('A', 'd'), ('M', 'a'), ('K', 'xy')])
    ask = random.choice(['perp_count', 'slant_count'])
    if ask == 'perp_count':
        noidungcauhoi = ('Từ một điểm $%s$ nằm ngoài đường thẳng $%s$, ta có thể kẻ được bao nhiêu đường vuông góc đến đường thẳng $%s$?' % (A, d, d))
        da = 'Duy nhất $1$ đường vuông góc'
        distractors = ['Vô số đường vuông góc', '$2$ đường vuông góc', 'Không kẻ được đường vuông góc nào']
        loigiai = ('Qua một điểm $%s$ nằm ngoài đường thẳng $%s$ cho trước, có một và chỉ một đường thẳng đi qua $%s$ và vuông góc với $%s$. Do đó chỉ kẻ được duy nhất $1$ đường vuông góc.' % (A, d, A, d))
    else:
        noidungcauhoi = ('Từ một điểm $%s$ nằm ngoài đường thẳng $%s$, ta có thể kẻ được bao nhiêu đường xiên đến đường thẳng $%s$?' % (A, d, d))
        da = 'Vô số đường xiên'
        distractors = ['Duy nhất $1$ đường xiên', 'Chỉ kẻ được $2$ đường xiên', 'Chỉ kẻ được $3$ đường xiên']
        loigiai = ('Vì trên đường thẳng $%s$ có vô số điểm khác chân đường vuông góc hạ từ $%s$ xuống $%s$, nên ta có thể kẻ được vô số đường xiên từ $%s$ đến đường thẳng $%s$.' % (d, A, d, A, d))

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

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

def bt_dang8_p1_b2_c9_hh7(self):
    # Dạng 8: Đường cao của tam giác ứng với một cạnh là khoảng cách từ đỉnh đối diện đến đường thẳng chứa cạnh đó
    h_val = random.choice([Decimal('4.5'), Decimal('5.2'), Decimal('6'), Decimal('7.5')])
    b_val = h_val + Decimal('2.4')
    c_val = h_val + Decimal('1.5')
    tri = random.choice([('A', 'B', 'C', 'H'), ('M', 'N', 'P', 'K')])
    A, B, C, H = tri

    noidungcauhoi = ('Cho $\\Delta %s%s%s$ có đường cao $%s%s = %s\\text{ cm}$ ứng với cạnh $%s%s$ ($%s$ là chân đường vuông góc hạ từ $%s$ xuống đường thẳng $%s%s$). Biết $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$. Khoảng cách từ đỉnh $%s$ đến đường thẳng $%s%s$ bằng:'
                     % (A, B, C, A, H, fmt_num(h_val), B, C, H, A, B, C, A, B, fmt_num(c_val), A, C, fmt_num(b_val), A, B, C))
    da = '$%s\\text{ cm}$' % fmt_num(h_val)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(c_val),
        '$%s\\text{ cm}$' % fmt_num(b_val),
        '$%s\\text{ cm}$' % fmt_num((b_val + c_val) / Decimal(2))
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Độ dài đường cao $%s%s$ của $\\Delta %s%s%s$ ứng với cạnh $%s%s$ (kẻ vuông góc từ $%s$ xuống đường thẳng $%s%s$) chính là khoảng cách từ đỉnh $%s$ đến đường thẳng $%s%s$. Vậy khoảng cách cần tìm là $%s\\text{ cm}$.'
               % (A, H, A, B, C, B, C, A, B, C, A, B, C, fmt_num(h_val)))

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

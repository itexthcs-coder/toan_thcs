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

def bt_dang12_p1_b2_c9_hh7(self):
    # Dạng 12: Xác định độ dài đường vuông góc (hoặc khoảng cách) từ tập hợp độ dài chưa gán tên
    h, s1, s2 = random.choice([
        (Decimal('3.8'), Decimal('5.2'), Decimal('6.4')),
        (Decimal('4.6'), Decimal('5.9'), Decimal('7.1')),
        (Decimal('5.4'), Decimal('6.8'), Decimal('8.3')),
        (Decimal('6.2'), Decimal('7.5'), Decimal('9.1')),
    ])
    vals = [s1, s2, h]
    random.shuffle(vals)
    A, d = random.choice([('A', 'd'), ('P', 'm')])

    noidungcauhoi = ('Từ điểm $%s$ nằm ngoài đường thẳng $%s$, kẻ một đường vuông góc và hai đường xiên đến $%s$. Biết độ dài ba đoạn thẳng kẻ được (không theo thứ tự) là $%s\\text{ cm}$; $%s\\text{ cm}$ và $%s\\text{ cm}$. Khoảng cách từ điểm $%s$ đến đường thẳng $%s$ bằng:'
                     % (A, d, d, fmt_num(vals[0]), fmt_num(vals[1]), fmt_num(vals[2]), A, d))
    da = '$%s\\text{ cm}$' % fmt_num(h)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(s1),
        '$%s\\text{ cm}$' % fmt_num(s2),
        '$%s\\text{ cm}$' % fmt_num((s1 + s2) / Decimal(2))
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì đường vuông góc là đường ngắn nhất trong các đường vuông góc và đường xiên kẻ từ $%s$ đến $%s$, nên độ dài đường vuông góc là giá trị nhỏ nhất trong ba số $%s < %s < %s$. Do đó khoảng cách từ $%s$ đến $%s$ bằng $%s\\text{ cm}$.'
               % (A, d, fmt_num(h), fmt_num(s1), fmt_num(s2), A, d, fmt_num(h)))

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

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

def bt_dang11_p1_b2_c9_hh7(self):
    # Dạng 11: Tìm độ dài hợp lệ của đường xiên khi biết độ dài đường vuông góc
    h = random.choice([Decimal('4.5'), Decimal('5.6'), Decimal('6.2'), Decimal('7.4')])
    ans_good = h + Decimal('1.3')
    w1 = h
    w2 = h - Decimal('0.8')
    w3 = h - Decimal('1.7')
    A, H, M, d = random.choice([('A', 'H', 'M', 'd'), ('B', 'K', 'N', 'a')])

    noidungcauhoi = ('Từ điểm $%s$ nằm ngoài đường thẳng $%s$, kẻ đường vuông góc $%s%s = %s\\text{ cm}$ ($%s \\in %s$). Lấy điểm $%s$ trên $%s$ ($%s \\neq %s$). Độ dài đường xiên $%s%s$ có thể nhận giá trị nào dưới đây?'
                     % (A, d, A, H, fmt_num(h), H, d, M, d, M, H, A, M))
    da = '$%s\\text{ cm}$' % fmt_num(ans_good)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(w1),
        '$%s\\text{ cm}$' % fmt_num(w2),
        '$%s\\text{ cm}$' % fmt_num(w3)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Theo định lí quan hệ giữa đường vuông góc và đường xiên, đường vuông góc $%s%s$ là ngắn nhất nên $%s%s > %s%s = %s\\text{ cm}$. Trong các phương án đã cho, chỉ có $%s\\text{ cm} > %s\\text{ cm}$.'
               % (A, H, A, M, A, H, fmt_num(h), fmt_num(ans_good), fmt_num(h)))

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

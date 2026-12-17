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

def bt_dang20_p1_b2_c9_hh7(self):
    # Dạng 20: Đánh giá khoảng cách từ một điểm đến đường thẳng qua hai đường xiên (tìm giá trị chặn trên)
    s1, s2 = random.choice([
        (Decimal('4.6'), Decimal('5.4')),
        (Decimal('5.2'), Decimal('6.8')),
        (Decimal('6.4'), Decimal('7.6')),
        (Decimal('7.5'), Decimal('8.5')),
    ])
    avg_val = (s1 + s2) / Decimal(2)
    min_s = min(s1, s2)
    ans_good = min_s - Decimal('0.8')

    noidungcauhoi = ('Cho điểm $A$ nằm ngoài đường thẳng $d$, từ $A$ kẻ hai đường xiên $AM = %s\\text{ cm}$ và $AN = %s\\text{ cm}$ đến $d$ ($M, N \\in d$). Khoảng cách $h$ từ điểm $A$ đến đường thẳng $d$ có thể nhận giá trị nào sau đây?'
                     % (fmt_num(s1), fmt_num(s2)))
    da = '$h = %s\\text{ cm}$' % fmt_num(ans_good)
    distractors = [
        '$h = %s\\text{ cm}$' % fmt_num(min_s),
        '$h = %s\\text{ cm}$' % fmt_num(avg_val),
        '$h = %s\\text{ cm}$' % fmt_num(max(s1, s2) + Decimal('0.4'))
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Gọi $AH$ là đường vuông góc kẻ từ $A$ đến $d$ ($h = AH$). Theo định lí quan hệ giữa đường vuông góc và đường xiên, ta có $h < AM = %s\\text{ cm}$ và $h < AN = %s\\text{ cm}$, do đó $h < %s\\text{ cm}$ (và hiển nhiên $h < \\dfrac{%s + %s}{2} = %s\\text{ cm}$). Trong các phương án đã cho, chỉ có $h = %s\\text{ cm}$ thỏa mãn.'
               % (fmt_num(s1), fmt_num(s2), fmt_num(min_s), fmt_num(s1), fmt_num(s2), fmt_num(avg_val), fmt_num(ans_good)))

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

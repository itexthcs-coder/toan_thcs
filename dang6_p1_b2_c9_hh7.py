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

def bt_dang6_p1_b2_c9_hh7(self):
    # Dạng 6: Khoảng cách từ một đỉnh đến đường thẳng chứa cạnh của hình chữ nhật
    ab = random.choice([3, 4, 5, Decimal('4.5')])
    bc = random.choice([6, 7, 8, Decimal('7.2')])
    ask_pair = random.choice([('C', 'AB', bc, ab), ('D', 'BC', ab, bc), ('A', 'CD', bc, ab)])
    pt, side, ans_val, other_val = ask_pair
    foot = {'AB': 'B', 'BC': 'C', 'CD': 'D'}[side]

    noidungcauhoi = ('Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Khoảng cách từ điểm $%s$ đến đường thẳng $%s$ bằng bao nhiêu?'
                     % (fmt_num(ab), fmt_num(bc), pt, side))
    da = '$%s\\text{ cm}$' % fmt_num(ans_val)
    distractors = [
        '$%s\\text{ cm}$' % fmt_num(other_val),
        '$%s\\text{ cm}$' % fmt_num(ab + bc),
        '$0\\text{ cm}$'
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $ABCD$ là hình chữ nhật nên $%s%s \\perp %s$ tại $%s$. Do đó khoảng cách từ điểm $%s$ đến đường thẳng $%s$ chính là độ dài đoạn $%s%s = %s\\text{ cm}$.'
               % (pt, foot, side, foot, pt, side, pt, foot, fmt_num(ans_val)))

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

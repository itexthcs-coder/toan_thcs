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

def bt_dang16_p1_b3_c9_hh7(self):
    # Dạng 16: Tính chu vi lớn nhất (hoặc nhỏ nhất) khi cạnh thứ ba có độ dài nguyên
    a, b = random.choice([(4, 7), (5, 9), (6, 11), (Decimal('3.5'), Decimal('6.5'))])
    ask_max = random.choice([True, False])
    if ask_max:
        c_val = int(a + b) - 1 if (a + b) == int(a + b) else int(a + b)
        P = a + b + c_val
        noidungcauhoi = ('Cho tam giác có hai cạnh dài $%s\\text{ cm}$ và $%s\\text{ cm}$, cạnh thứ ba có độ dài là một số nguyên (tính theo $\\text{cm}$). Chu vi \\textbf{lớn nhất} có thể của tam giác đó là:' % (fmt_num(a), fmt_num(b)))
        da = '$%s\\text{ cm}$' % fmt_num(P)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(P + 1),
            '$%s\\text{ cm}$' % fmt_num(P - 1),
            '$%s\\text{ cm}$' % fmt_num(P + 2)
        ]
        loigiai = ('Cạnh thứ ba $c$ thỏa mãn $c < %s + %s = %s\\text{ cm}$. Vì $c$ là số nguyên nên giá trị lớn nhất của $c$ là $%s\\text{ cm}$. Chu vi lớn nhất là $%s + %s + %s = %s\\text{ cm}$.'
                   % (fmt_num(a), fmt_num(b), fmt_num(a + b), c_val, fmt_num(a), fmt_num(b), c_val, fmt_num(P)))
    else:
        c_val = int(b - a) + 1
        P = a + b + c_val
        noidungcauhoi = ('Cho tam giác có hai cạnh dài $%s\\text{ cm}$ và $%s\\text{ cm}$, cạnh thứ ba có độ dài là một số nguyên (tính theo $\\text{cm}$). Chu vi \\textbf{nhỏ nhất} có thể của tam giác đó là:' % (fmt_num(a), fmt_num(b)))
        da = '$%s\\text{ cm}$' % fmt_num(P)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(P - 1),
            '$%s\\text{ cm}$' % fmt_num(P + 1),
            '$%s\\text{ cm}$' % fmt_num(P - 2)
        ]
        loigiai = ('Cạnh thứ ba $c$ thỏa mãn $c > %s - %s = %s\\text{ cm}$. Vì $c$ là số nguyên nên giá trị nhỏ nhất của $c$ là $%s\\text{ cm}$. Chu vi nhỏ nhất là $%s + %s + %s = %s\\text{ cm}$.'
                   % (fmt_num(b), fmt_num(a), fmt_num(b - a), c_val, fmt_num(a), fmt_num(b), c_val, fmt_num(P)))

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

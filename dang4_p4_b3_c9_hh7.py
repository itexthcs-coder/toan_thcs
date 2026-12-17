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

def bt_dang4_p4_b3_c9_hh7(self):
    b1 = random.choice([6, 7, 8, 9])
    ab2, bc2 = random.choice([(2, 6), (3, 7), (3, 8)])
    low2 = bc2 - ab2 + 1
    cands2 = list(range(low2, bc2))
    c_str = '; '.join(str(v) for v in cands2)

    noidungcauhoi = (
        'Giải hai bài toán sau (biết các độ dài đều tính theo $\\text{cm}$ và độ dài cạnh cần tìm là số nguyên):\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho $\\Delta ABC$ có $AB = 1\\text{ cm}$ và $BC = %s\\text{ cm}$. Hãy tìm độ dài cạnh $CA$ và cho biết $\\Delta ABC$ là tam giác gì?\n'
        '\\item Cho $\\Delta MNP$ có $MN = %s\\text{ cm}$, $NP = %s\\text{ cm}$ và $NP$ là cạnh lớn nhất hẳn trong tam giác ($MP < NP$). Hãy tìm tất cả các độ dài có thể của cạnh $MP$ và tính chu vi nhỏ nhất của $\\Delta MNP$.\n'
        '\\end{enumEX}'
        % (b1, ab2, bc2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta ABC$: $BC - AB < CA < BC + AB$, tức là $%s - 1 < CA < %s + 1$, hay $%s < CA < %s$.\\\\\n'
        'Vì $CA$ là số nguyên nên $CA = %s\\text{ cm}$.\\\\\n'
        'Vì $CA = BC = %s\\text{ cm}$ nên $\\Delta ABC$ là tam giác cân tại $C$.\n'
        '\\item Trong $\\Delta MNP$, theo bất đẳng thức tam giác ta có $NP - MN < MP < NP + MN$, tức là $%s < MP < %s$.\\\\\n'
        'Kết hợp điều kiện $MP < NP = %s$ và $MP \\in \\mathbb{Z}$, ta được $%s < MP < %s$, suy ra $MP \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\\\\\n'
        'Chu vi nhỏ nhất của $\\Delta MNP$ đạt được khi $MP = %s\\text{ cm}$ và bằng $%s + %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (b1, b1, b1 - 1, b1 + 1, b1, b1,
           bc2 - ab2, ab2 + bc2, bc2, bc2 - ab2, bc2, c_str,
           cands2[0], ab2, bc2, cands2[0], ab2 + bc2 + cands2[0])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

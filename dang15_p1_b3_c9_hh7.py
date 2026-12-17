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

def bt_dang15_p1_b3_c9_hh7(self):
    # Dạng 15: Tìm độ dài nguyên của cạnh CA khi biết BC là cạnh dài nhất hẳn (Bài 9.11b SGK)
    ab, bc = random.choice([(2, 5), (2, 6), (2, 7), (3, 7)])
    # With ab = 2 -> bc - 2 < CA < bc => only CA = bc - 1 when CA < bc!
    # For (3, 7): 4 < CA < 7 -> {5, 6}; keep only ab = 2 so CA is strictly unique = bc - 1!
    ab, bc = random.choice([(2, 5), (2, 6), (2, 7), (2, 8)])
    ca = bc - 1

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $BC$ là cạnh có độ dài lớn hơn hẳn hai cạnh còn lại ($CA < BC$). Biết độ dài cạnh $CA$ (theo $\\text{cm}$) là một số nguyên, khi đó $CA$ bằng:' % (ab, bc))
    da = '$%s\\text{ cm}$' % ca
    distractors = [
        '$%s\\text{ cm}$' % bc,
        '$%s\\text{ cm}$' % (bc - 2),
        '$%s\\text{ cm}$' % (bc + 1)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Theo bất đẳng thức tam giác, ta có $BC - AB < CA < BC + AB$, tức là $%s - %s < CA < %s + %s$, suy ra $%s < CA < %s$. Kết hợp điều kiện $CA < BC = %s$ và $CA$ là số nguyên, ta thu được duy nhất $CA = %s\\text{ cm}$.'
               % (bc, ab, bc, ab, bc - ab, bc + ab, bc, ca))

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

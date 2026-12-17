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

def bt_dang4_p3_b3_c9_hh7(self):
    ab, bc = random.choice([(3, 8), (4, 9), (4, 11), (5, 12)])
    ca_max = bc - 1
    P_max = ab + bc + ca_max
    kq_str = str(P_max)

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $BC$ là cạnh có độ dài lớn hơn hẳn hai cạnh còn lại ($CA < BC$). Biết độ dài cạnh $CA$ (tính theo $\\text{cm}$) là một số nguyên, tính chu vi lớn nhất có thể của $\\Delta ABC$ (theo đơn vị $\\text{cm}$).'
                     % (ab, bc))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Theo bất đẳng thức tam giác, $%s - %s < CA < %s + %s$, tức là $%s < CA < %s$.\\\\\n'
               'Kết hợp với điều kiện $CA < BC = %s$ và $CA \\in \\mathbb{Z}$, giá trị lớn nhất của $CA$ là $%s\\text{ cm}$.\\\\\n'
               'Chu vi lớn nhất của $\\Delta ABC$ là $%s + %s + %s = %s\\text{ cm}$.'
               % (bc, ab, bc, ab, bc - ab, ab + bc, bc, ca_max, ab, bc, ca_max, P_max))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

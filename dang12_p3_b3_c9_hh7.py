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

def bt_dang12_p3_b3_c9_hh7(self):
    P = random.choice([20, 24, 28, 36])
    half_P = P // 2
    ans = half_P - 1
    kq_str = str(ans)

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$. Lấy điểm $M$ nằm giữa $A$ và $B$, điểm $N$ nằm giữa $A$ và $C$. Nếu độ dài đoạn thẳng $MN$ (tính theo $\\text{cm}$) là một số nguyên thì giá trị lớn nhất có thể có của $MN$ bằng bao nhiêu?'
                     % P)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta AMN$, ta có $MN < AM + AN$.\\\\\n'
               'Nối $M$ với $C$, ta có $MN < MC + CN < MB + BC + CN$.\\\\\n'
               'Cộng hai bất đẳng thức trên lại được $2MN < (AM + MB) + (AN + CN) + BC = %s\\text{ cm} \\Rightarrow MN < %s\\text{ cm}$.\\\\\n'
               'Vì $MN \\in \\mathbb{Z}$ nên giá trị lớn nhất có thể của $MN$ là $%s\\text{ cm}$.'
               % (P, half_P, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang8_p3_b3_c9_hh7(self):
    P = random.choice([18, 22, 26, 30])
    ans = P - 1
    kq_str = str(ans)

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$. Lấy điểm $D$ nằm giữa $B$ và $C$, điểm $E$ nằm giữa $A$ và $C$. Nếu tổng độ dài $AD + BE$ (tính theo $\\text{cm}$) là một số nguyên thì giá trị lớn nhất có thể có của tổng đó bằng bao nhiêu?'
                     % P)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Áp dụng Bài 9.13 SGK, độ dài đoạn thẳng nối đỉnh với một điểm nằm giữa cạnh đối diện luôn nhỏ hơn nửa chu vi $\\Delta ABC$, tức là $AD < \\dfrac{%s}{2}$ và $BE < \\dfrac{%s}{2}$.\\\\\n'
               'Cộng vế theo vế suy ra $AD + BE < %s\\text{ cm}$.\\\\\n'
               'Vì $AD + BE$ là số nguyên nên giá trị lớn nhất có thể là $%s - 1 = %s\\text{ cm}$.'
               % (P, P, P, P, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

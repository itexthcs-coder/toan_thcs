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

def bt_dang18_p3_b3_c9_hh7(self):
    d1, d2 = random.choice([
        (Decimal('3.2'), Decimal('5.4')),
        (Decimal('2.6'), Decimal('6.1')),
        (Decimal('3.7'), Decimal('5.8')),
        (Decimal('4.3'), Decimal('7.5')),
    ])
    diff_d = d2 - d1
    sum_d = d1 + d2
    c_min = int(diff_d) + 1
    c_max = int(sum_d)
    ans = c_max - c_min
    kq_str = str(ans)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (1.5,2.3);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Trên bản đồ quy hoạch, ba trạm kiểm lâm $A, B, C$ không thẳng hàng. Biết khoảng cách đường chim bay từ $A$ đến $B$ là $%s\\text{ km}$ và từ $B$ đến $C$ là $%s\\text{ km}$. Nếu khoảng cách $AC$ (tính theo $\\text{km}$) là một số nguyên, tính hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất có thể có của khoảng cách $AC$. %s'
                     % (fmt_num(d1), fmt_num(d2), tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta ABC$, theo bất đẳng thức tam giác ta có $%s - %s < AC < %s + %s$, hay $%s < AC < %s$.\\\\\n'
               'Vì $AC$ là số nguyên nên giá trị nhỏ nhất là $%s\\text{ km}$ và giá trị lớn nhất là $%s\\text{ km}$.\\\\\n'
               'Hiệu giữa hai giá trị đó là $%s - %s = %s\\text{ km}$.'
               % (fmt_num(d2), fmt_num(d1), fmt_num(d2), fmt_num(d1), fmt_num(diff_d), fmt_num(sum_d), c_min, c_max, c_max, c_min, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

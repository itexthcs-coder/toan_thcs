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

def bt_dang11_p3_b3_c9_hh7(self):
    P = random.choice([20, 24, 28, 32])
    half_P = P // 2
    s_min = half_P + 1
    s_max = P - 1
    ans = s_min + s_max
    kq_str = str(ans)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.7,2.6);\n'
        '\\coordinate (M) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(A) (M)--(B) (M)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$ và điểm $M$ nằm bên trong $\\Delta ABC$. Biết tổng $MA + MB + MC$ (tính theo $\\text{cm}$) là một số nguyên. Tính tổng của giá trị nguyên nhỏ nhất và giá trị nguyên lớn nhất có thể có của $MA + MB + MC$. %s'
                     % (P, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Áp dụng bất đẳng thức tam giác và kết quả Bài 9.12 SGK, ta có $\\dfrac{P}{2} < MA + MB + MC < P$, tức là $%s < MA + MB + MC < %s$.\\\\\n'
               'Vì $MA + MB + MC \\in \\mathbb{Z}$ nên giá trị nguyên nhỏ nhất là $%s\\text{ cm}$ và giá trị nguyên lớn nhất là $%s\\text{ cm}$.\\\\\n'
               'Tổng hai giá trị đó là $%s + %s = %s$.'
               % (half_P, P, s_min, s_max, s_min, s_max, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

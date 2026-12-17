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

def bt_dang20_p1_b3_c9_hh7(self):
    # Dạng 20: Đánh giá tổng khoảng cách từ một điểm trong tam giác đến ba đỉnh qua nửa chu vi
    P = random.choice([16, 20, 24, 30])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.7,2.8);\n'
        '\\coordinate (M) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(A) (M)--(B) (M)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$ và điểm $M$ nằm bên trong $\\Delta ABC$ (như hình vẽ). Khẳng định nào sau đây \\textbf{luôn đúng} về tổng $MA + MB + MC$? %s' % (P, tikz))
    da = '$MA + MB + MC > %s\\text{ cm}$' % half_P
    distractors = [
        '$MA + MB + MC < %s\\text{ cm}$' % half_P,
        '$MA + MB + MC = %s\\text{ cm}$' % half_P,
        '$MA + MB + MC > %s\\text{ cm}$' % P
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Áp dụng bất đẳng thức tam giác cho ba tam giác $MAB, MBC, MCA$, ta có $MA + MB > AB$, $MB + MC > BC$, $MC + MA > CA$.\\\\\n'
               'Cộng vế theo vế suy ra $2(MA + MB + MC) > AB + BC + CA = %s\\text{ cm}$, do đó $MA + MB + MC > \\dfrac{%s}{2} = %s\\text{ cm}$.' % (P, P, half_P))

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

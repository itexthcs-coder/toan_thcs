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

def bt_dang12_p4_b3_c9_hh7(self):
    P = random.choice([18, 22, 26, 30])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.6,2.8);\n'
        '\\coordinate (M) at (0.8,1.4);\n'
        '\\coordinate (N) at (3.0,1.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
        '\\draw[line width=1pt, dashed] (M)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$. Lấy điểm $M$ nằm giữa $A$ và $B$, điểm $N$ nằm giữa $A$ và $C$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nối $M$ với $C$, hãy chứng minh $MN < AM + AN$ và $MN < MB + BC + CN$.\n'
        '\\item Từ câu a), chứng minh $MN$ nhỏ hơn nửa chu vi $\\Delta ABC$ và tìm giá trị nguyên lớn nhất của $MN$ (theo $\\text{cm}$).\n'
        '\\end{enumEX}'
        % (P, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta AMN$, ta có $MN < AM + AN$.\\\\\n'
        'Áp dụng bất đẳng thức tam giác cho $\\Delta MNC$, ta có $MN < MC + CN$.\\\\\n'
        'Mà trong $\\Delta MBC$ lại có $MC < MB + BC$, do đó $MN < MB + BC + CN$.\n'
        '\\item Cộng vế theo vế hai bất đẳng thức $MN < AM + AN$ và $MN < MB + BC + CN$, ta được:\\\\\\\\\n'
        '$2MN < (AM + MB) + (AN + CN) + BC = AB + AC + BC = %s\\text{ cm}$.\\\\\n'
        'Suy ra $MN < \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\\n'
        'Nếu $MN$ là số nguyên thì giá trị lớn nhất có thể có của $MN$ là $%s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (P, P, half_P, half_P - 1)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

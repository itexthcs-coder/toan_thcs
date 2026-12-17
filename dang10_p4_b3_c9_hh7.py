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

def bt_dang10_p4_b3_c9_hh7(self):
    P = random.choice([18, 22, 26])
    half_P = P // 2
    vals = list(range(half_P + 1, P))
    v_str = '; '.join(str(v) for v in vals)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (A) at (1.7,2.7);\n'
        '\\coordinate (M) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(A) (M)--(B) (M)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$ và điểm $M$ nằm bên trong $\\Delta ABC$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $MA + MB + MC > %s\\text{ cm}$ (lớn hơn nửa chu vi tam giác $ABC$).\n'
        '\\item Biết kết quả Bài 9.12 SGK là $MA + MB < CA + CB$, hãy chứng minh $MA + MB + MC < %s\\text{ cm}$ và liệt kê các giá trị nguyên (theo $\\text{cm}$) mà tổng $MA + MB + MC$ có thể nhận.\n'
        '\\end{enumEX}'
        % (P, tikz, half_P, P)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho ba tam giác $MAB, MBC, MCA$, ta có:\\\\\\\\\n'
        '$MA + MB > AB$; $MB + MC > BC$; $MC + MA > CA$.\\\\\n'
        'Cộng vế theo vế ba bất đẳng thức trên:\\\\\\\\\n'
        '$2(MA + MB + MC) > AB + BC + CA = %s\\text{ cm} \\Rightarrow MA + MB + MC > %s\\text{ cm}$.\n'
        '\\item Tương tự tính chất $MA + MB < CA + CB$, ta có:\\\\\\\\\n'
        '$MB + MC < AB + AC$ và $MC + MA < BC + BA$.\\\\\n'
        'Cộng cả ba bất đẳng thức và chia cho $2$, ta được $MA + MB + MC < AB + BC + CA = %s\\text{ cm}$.\\\\\n'
        'Kết hợp $%s < MA + MB + MC < %s$, các giá trị nguyên của tổng là $\\{%s\\}$ (đơn vị $\\text{cm}$).\n'
        '\\end{enumEX}'
        % (P, half_P, P, half_P, P, v_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

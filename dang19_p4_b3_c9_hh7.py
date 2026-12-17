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

def bt_dang19_p4_b3_c9_hh7(self):
    P = random.choice([36, 42, 48])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.6,2.7);\n'
        '\\coordinate (D) at (2.4,0);\n'
        '\\coordinate (E) at (2.9,1.45);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (B)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một công viên hình tam giác $ABC$ có chu vi hàng rào bao quanh bằng $%s\\text{ m}$. Ban quản lí mở cổng $A$ làm lối đi thẳng tới vị trí $D$ nằm giữa $B$ và $C$, đồng thời mở cổng $B$ làm lối đi thẳng tới vị trí $E$ nằm giữa $A$ và $C$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh chiều dài lối đi $AD < %s\\text{ m}$.\n'
        '\\item Chứng minh tổng chiều dài hai lối đi $AD + BE < %s\\text{ m}$. Nếu vật liệu lát đường chỉ đủ làm đúng $%s\\text{ m}$ lối đi thì có chắc chắn lát đủ cho cả hai lối đi $AD$ và $BE$ hay không? Vì sao?\n'
        '\\end{enumEX}'
        % (P, tikz, half_P, P, P)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta ABD$ và $\\Delta ACD$, ta có $AD < AB + BD$ và $AD < AC + CD$.\\\\\n'
        'Cộng vế theo vế suy ra $2AD < AB + AC + (BD + CD) = %s\\text{ m} \\Rightarrow AD < %s\\text{ m}$.\n'
        '\\item Tương tự, xét $\\Delta BAE$ và $\\Delta BCE$ ta cũng có $BE < %s\\text{ m}$.\\\\\n'
        'Cộng hai bất đẳng thức trên suy ra $AD + BE < %s + %s = %s\\text{ m}$.\\\\\n'
        'Vì tổng chiều dài hai lối đi luôn nhỏ hơn $%s\\text{ m}$ nên vật liệu đủ làm $%s\\text{ m}$ chắc chắn lát đủ (và còn dư) cho cả hai lối đi.\n'
        '\\end{enumEX}'
        % (P, half_P, half_P, half_P, half_P, P, P, P)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

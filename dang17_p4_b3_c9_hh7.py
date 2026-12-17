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

def bt_dang17_p4_b3_c9_hh7(self):
    a, b, c_good1, c_good2, c_bad1, c_bad2 = random.choice([
        (6, 10, 8, 12, 4, 17),
        (5, 9, 7, 11, 3, 14),
        (7, 12, 9, 15, 5, 20),
    ])
    p1 = a + b + c_good1
    p2 = a + b + c_good2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.4,0);\n'
        '\\coordinate (C) at (1.8,2.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Bác thợ mộc có hai thanh gỗ dài $%s\\text{ dm}$ và $%s\\text{ dm}$, muốn chọn thêm một thanh gỗ thứ ba từ bốn thanh có sẵn độ dài $%s\\text{ dm}$; $%s\\text{ dm}$; $%s\\text{ dm}$; $%s\\text{ dm}$ để ghép thành một khung gỗ hình tam giác $ABC$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm điều kiện độ dài cho thanh gỗ thứ ba và kiểm tra xem những thanh nào trong bốn thanh trên ghép được thành tam giác, thanh nào không ghép được? Vì sao?\n'
        '\\item Tính chu vi của các khung gỗ hình tam giác ghép được ở câu a) và cho biết khung nào có chu vi lớn hơn bao nhiêu $\\text{dm}$.\n'
        '\\end{enumEX}'
        % (a, b, c_bad1, c_good1, c_good2, c_bad2, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Gọi $x$ (theo $\\text{dm}$) là độ dài thanh gỗ thứ ba. Theo bất đẳng thức tam giác, ta cần $%s - %s < x < %s + %s$, tức là $%s < x < %s$.\\\\\n'
        'Đối chiếu bốn thanh đã cho:\\\\\\\\\n'
        '- Thanh $%s\\text{ dm}$ và thanh $%s\\text{ dm}$ nằm trong khoảng $(%s; %s)$ nên ghép được thành tam giác.\\\\\n'
        '- Thanh $%s\\text{ dm}$ không lớn hơn $%s\\text{ dm}$ (lại có $%s + %s \\le %s$) và thanh $%s\\text{ dm}$ không nhỏ hơn $%s\\text{ dm}$ nên không ghép được thành tam giác.\n'
        '\\item Chu vi các khung gỗ ghép được lần lượt là:\\\\\\\\\n'
        '$P_1 = %s + %s + %s = %s\\text{ dm}$ và $P_2 = %s + %s + %s = %s\\text{ dm}$.\\\\\n'
        'Khung thứ hai có chu vi lớn hơn khung thứ nhất là $%s - %s = %s\\text{ dm}$.\n'
        '\\end{enumEX}'
        % (b, a, b, a, b - a, a + b,
           c_good1, c_good2, b - a, a + b,
           c_bad1, b - a, a, c_bad1, b, c_bad2, a + b,
           a, b, c_good1, p1, a, b, c_good2, p2, p2, p1, p2 - p1)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

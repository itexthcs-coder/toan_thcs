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

def bt_dang18_p4_b1_c9_hh7(self):
    ang_A, ang_B = random.choice([(48, 74), (54, 82), (44, 68), (52, 78)])
    ang_C = 180 - ang_A - ang_B
    # Always: A < C < B or C < A < B; compute exact sorted order dynamically
    d1, d2, d3, v = random.choice([
        (90, 120, 150, 30),
        (80, 110, 140, 40),
        (75, 105, 135, 30),
        (100, 140, 180, 40),
    ])
    pairs = sorted([(ang_A, '\\widehat{A}', 'BC'), (ang_B, '\\widehat{B}', 'AC'), (ang_C, '\\widehat{C}', 'AB')], key=lambda t: t[0])
    side_len = {pairs[0][2]: d1, pairs[1][2]: d2, pairs[2][2]: d3}
    ab_len, bc_len, ac_len = side_len['AB'], side_len['BC'], side_len['AC']
    far_buoy = 'B' if ab_len > ac_len else 'C'
    far_dist = max(ab_len, ac_len)
    total_dist = 2 * far_dist
    time_min = Decimal(total_dist) / Decimal(v)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.5,0);\n'
        '\\coordinate (C) at (3.2,2.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Ba phao cứu sinh đặt tại $A, B, C$ trên mặt hồ tạo thành $\\Delta ABC$. Từ đài quan sát, nhân viên đo được $\\widehat{A} = %s^{\\circ}$ và $\\widehat{B} = %s^{\\circ}$. Kết quả đo khoảng cách giữa ba cặp phao (không theo đúng thứ tự) là $%s\\text{ m}$; $%s\\text{ m}$; $%s\\text{ m}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính $\\widehat{C}$, sắp xếp ba cạnh của $\\Delta ABC$ theo thứ tự từ bé đến lớn và xác định chính xác độ dài $AB, BC, AC$.\n'
        '\\item Một nhân viên cứu hộ xuất phát từ phao $A$, bơi thẳng đến phao xa hơn trong hai phao $B, C$ rồi bơi thẳng quay về $A$ với vận tốc $%s\\text{ m/phút}$. Tính tổng thời gian bơi của nhân viên đó.\n'
        '\\end{enumEX}'
        % (ang_A, ang_B, d2, d3, d1, tikz, v)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABC$, ta có $\\widehat{C} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Sắp xếp ba góc từ bé đến lớn: $%s < %s < %s$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$).\\\\\n'
        'Theo định lí quan hệ giữa góc và cạnh đối diện, thứ tự độ dài ba cạnh từ bé đến lớn là $%s < %s < %s$.\\\\\n'
        'Đối chiếu với $%s < %s < %s$, ta xác định được: $AB = %s\\text{ m}$, $BC = %s\\text{ m}$, $AC = %s\\text{ m}$.\n'
        '\\item Trong hai khoảng cách từ $A$ đến $B$ và $C$, vì $A%s = %s\\text{ m}$ lớn hơn cạnh còn lại nên nhân viên bơi đến phao $%s$ rồi quay về $A$.\\\\\n'
        'Tổng quãng đường bơi là $2 \\cdot %s = %s\\text{ m}$.\\\\\n'
        'Thời gian bơi của nhân viên cứu hộ là $\\dfrac{%s}{%s} = %s\\text{ phút}$.\n'
        '\\end{enumEX}'
        % (ang_A, ang_B, ang_C,
           pairs[0][1], pairs[1][1], pairs[2][1],
           pairs[0][0], pairs[1][0], pairs[2][0],
           pairs[0][2], pairs[1][2], pairs[2][2],
           d1, d2, d3, ab_len, bc_len, ac_len,
           far_buoy, far_dist, far_buoy,
           far_dist, total_dist, total_dist, v, fmt_num(time_min))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

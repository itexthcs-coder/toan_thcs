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

def bt_dang16_p4_b3_c9_hh7(self):
    ab_dist, c1_a, c1_b, cost = random.choice([
        (120, 70, 65, 80),
        (150, 90, 80, 100),
        (180, 100, 95, 90),
    ])
    extra_m = (c1_a + c1_b) - ab_dist
    extra_money = extra_m * cost

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,0);\n'
        '\\coordinate (R) at (4.6,0);\n'
        '\\coordinate (A) at (0.6,2.0);\n'
        '\\coordinate (B) at (3.8,-1.2);\n'
        '\\coordinate (C) at (2.6,0);\n'
        '\\coordinate (C1) at (0.9,0);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(C1)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (C1) circle (1pt) node[below left] {$C\'$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một trạm biến áp $A$ và khu dân cư $B$ ở hai bên bờ sông có khoảng cách đường thẳng $AB = %s\\text{ m}$. Đoạn $AB$ cắt bờ sông phía khu dân cư (coi là đường thẳng $d$) tại điểm $C$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao nếu dựng cột điện tại $C$ trên đoạn $AB$ thì tổng độ dài dây dẫn điện $CA + CB$ cần sử dụng là ngắn nhất so với mọi vị trí $C\'$ khác $C$ trên $d$.\n'
        '\\item Một phương án khác dự kiến đặt cột tại $C\'$ sao cho $C\'A = %s\\text{ m}$ và $C\'B = %s\\text{ m}$. Biết giá mỗi mét dây dẫn là $%s$ nghìn đồng, hỏi phương án tại $C\'$ tốn hơn phương án tại $C$ bao nhiêu mét dây và bao nhiêu tiền?\n'
        '\\end{enumEX}'
        % (ab_dist, tikz, c1_a, c1_b, cost)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nếu đặt cột điện tại $C$ nằm giữa $A$ và $B$ trên đoạn thẳng $AB$, tổng độ dài dây là $CA + CB = AB = %s\\text{ m}$.\\\\\n'
        'Nếu đặt cột tại $C\' \\in d$ ($C\' \\neq C$) thì $C\'$ không nằm trên đường thẳng $AB$, nên $A, B, C\'$ lập thành $\\Delta AC\'B$. Áp dụng bất đẳng thức tam giác cho $\\Delta AC\'B$, ta có $C\'A + C\'B > AB = CA + CB$.\\\\\n'
        'Vậy dựng cột điện tại $C$ cho tổng độ dài dây dẫn ngắn nhất.\n'
        '\\item Tổng chiều dài dây ở phương án tại $C\'$ là $%s + %s = %s\\text{ m}$.\\\\\n'
        'Số mét dây tốn thêm là $%s - %s = %s\\text{ m}$.\\\\\n'
        'Số tiền tốn thêm là $%s \\cdot %s = %s$ nghìn đồng.\n'
        '\\end{enumEX}'
        % (ab_dist, c1_a, c1_b, c1_a + c1_b, c1_a + c1_b, ab_dist, extra_m, extra_m, cost, extra_money)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

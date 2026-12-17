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

def bt_dang18_p4_b3_c9_hh7(self):
    ab, bc, ac, cost = random.choice([
        (12, 16, 20, 15),
        (10, 14, 18, 20),
        (14, 18, 22, 10),
    ])
    P = ab + bc + ac
    half_P = P // 2
    min_cost = half_P * cost
    max_cost = P * cost

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (1.6,2.6);\n'
        '\\coordinate (M) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(A) (M)--(B) (M)--(C);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Khoảng cách đường chim bay giữa ba siêu thị $A, B, C$ lần lượt là $AB = %s\\text{ km}$, $BC = %s\\text{ km}$ và $AC = %s\\text{ km}$. Một kho trung chuyển đặt tại điểm $M$ nằm bên trong $\\Delta ABC$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh tổng quãng đường thẳng từ kho $M$ đến ba siêu thị ($MA + MB + MC$) lớn hơn $%s\\text{ km}$ và nhỏ hơn $%s\\text{ km}$.\n'
        '\\item Biết chi phí vận chuyển tính theo đường chim bay là $%s$ nghìn đồng cho mỗi kilômét. Hãy chứng minh tổng chi phí vận chuyển cho ba chuyến thẳng $MA, MB, MC$ luôn nằm giữa hai mức $%s$ nghìn đồng và $%s$ nghìn đồng.\n'
        '\\end{enumEX}'
        % (ab, bc, ac, tikz, half_P, P, cost, min_cost, max_cost)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi $\\Delta ABC$ là $P = %s + %s + %s = %s\\text{ km}$.\\\\\n'
        'Áp dụng bất đẳng thức tam giác cho $\\Delta MAB, \\Delta MBC, \\Delta MCA$: $MA + MB > AB$, $MB + MC > BC$, $MC + MA > CA$. Cộng ba vế và chia cho $2$ được $MA + MB + MC > %s\\text{ km}$.\\\\\n'
        'Mặt khác, theo kết quả Bài 9.12 SGK ta có $MA + MB < CA + CB$, $MB + MC < AB + AC$, $MC + MA < BC + BA$. Cộng ba vế và chia cho $2$ được $MA + MB + MC < %s\\text{ km}$.\n'
        '\\item Nhân cả ba vế của $%s < MA + MB + MC < %s$ với đơn giá $%s$ nghìn đồng/km, ta được tổng chi phí $T = %s(MA + MB + MC)$ thỏa mãn:\\\\\\\\\n'
        '$%s \\cdot %s < T < %s \\cdot %s \\Leftrightarrow %s < T < %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
        % (ab, bc, ac, P, half_P, P, half_P, P, cost, cost, half_P, cost, P, cost, min_cost, max_cost)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

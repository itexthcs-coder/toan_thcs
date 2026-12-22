# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang9_p4_b2_c4_hh6(self):
    L = random.choice([16, 18, 20, 22])
    W = random.choice([8, 10, 12])
    # x1 = khoang cach tu nep gap o mep tren (< L/2), x2 = o mep duoi (< L/2)
    x1 = random.randint(2, L // 2 - 4)
    x2 = x1 + random.randint(2, 3)
    a = 2 * x1
    b = 2 * x2
    c = W + 1  # canh xien dai hon chieu rong
    alpha = random.choice([65, 70, 75, 80])
    beta = 180 - alpha
    cv = a + b + 2 * c

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, dashed] (0,0) rectangle (2,1.6);\n'
        '\\draw[line width=1pt] (0,0)--(1.6,0)--(0.9,1.6)--(0,1.6);\n'
        '\\draw[line width=1pt] (3.4,0)--(6.6,0)--(5.9,1.6)--(4.1,1.6)--cycle;\n'
        '\\draw[line width=1pt, dashed] (5.0,0)--(5.0,1.6);\n'
        '\\fill (3.4,0) circle (1pt) node[below left] {$D$};\n'
        '\\fill (6.6,0) circle (1pt) node[below right] {$C$};\n'
        '\\fill (5.9,1.6) circle (1pt) node[above right] {$B$};\n'
        '\\fill (4.1,1.6) circle (1pt) node[above left] {$A$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Gấp đôi một tờ giấy hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ theo chiều dài, sau đó lấy một điểm trên mép trên cách nếp gấp $%s\\text{ cm}$ và một điểm trên mép dưới cách nếp gấp $%s\\text{ cm}$, rồi cắt theo đoạn thẳng nối hai điểm đó và mở ra để được hình thang cân $ABCD$ (như hình vẽ Thực hành 4). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao hình $ABCD$ mở ra luôn là hình thang cân.\n'
        '\\item Tính độ dài đáy nhỏ $AB$, đáy lớn $CD$ của hình thang cân $ABCD$. Biết độ dài đường cắt (cạnh bên) là $%s\\text{ cm}$, tính chu vi của hình thang cân $ABCD$.\n'
        '\\item Giả sử góc $\\widehat{D} = %s^\\circ$ và hai góc kề mỗi cạnh bên bù nhau (có tổng bằng $180^\\circ$). Tính số đo các góc $\\widehat{C}, \\widehat{A}, \\widehat{B}$ của hình thang cân $ABCD$.\n'
        '\\end{enumEX}' % (L, W, x1, x2, tikz, c, alpha)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai mép trên và dưới của tờ giấy hình chữ nhật ban đầu song song với nhau, nên khi cắt và mở ra hai cạnh đáy $AB$ và $CD$ song song với nhau.\\\\\n'
        'Vì hai phần ở hai bên nếp gấp trùng khít vào nhau khi gấp đôi nên hai cạnh bên $AD$ và $BC$ có độ dài bằng nhau, và hai góc $\\widehat{D} = \\widehat{C}$. Do đó $ABCD$ là hình thang cân.\n'
        '\\item Khi mở đôi tờ giấy ra, độ dài đáy nhỏ là: $AB = 2 \\cdot %s = %s\\text{ (cm)}$; độ dài đáy lớn là: $CD = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì hai cạnh bên bằng nhau nên $AD = BC = %s\\text{ cm}$.\\\\\n'
        'Chu vi hình thang cân $ABCD$ là: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Trong hình thang cân $ABCD$, hai góc kề một đáy bằng nhau nên $\\widehat{C} = \\widehat{D} = %s^\\circ$.\\\\\n'
        'Vì $\\widehat{A} + \\widehat{D} = 180^\\circ$ nên $\\widehat{A} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\\n'
        'Tương tự, $\\widehat{B} = \\widehat{A} = %s^\\circ$.\n'
        '\\end{enumEX}' % (x1, a, x2, b, c, a, b, c, cv, alpha, alpha, beta, beta)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

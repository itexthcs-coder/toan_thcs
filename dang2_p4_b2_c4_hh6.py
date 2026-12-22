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

def bt_dang2_p4_b2_c4_hh6(self):
    a = random.randint(6, 12)
    b = random.randint(3, a - 1)
    m = random.randint(4, 8)
    n = random.randint(2, m - 1)
    # Dam bao bat dang thuc tam giac: |m-n| < a < m+n va |m-n| < b < m+n -> chon a, b, m, n hop li!
    # An toan: m in [6..10], n in [4..m-1], b in [m - n + 2 .. m + n - 2], a in [b + 1 .. m + n - 1]
    m = random.randint(6, 10)
    n = random.randint(4, m - 1)
    b = random.randint(m - n + 2, min(m + n - 2, 10))
    a = random.randint(b + 1, min(m + n - 1, 14))
    ac = 2 * m
    bd = 2 * n
    cv_iab = a + m + n
    cv_ibc = b + m + n
    cv_hbh = 2 * (a + b)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (B) at (3.2,0);\n'
        '\\coordinate (C) at (4.2,1.6); \\coordinate (D) at (1.0,1.6);\n'
        '\\coordinate (I) at (2.1,0.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (I) circle (1pt) node[above=3pt] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình bình hành $ABCD$ có $AB = %s\\text{ cm}, BC = %s\\text{ cm}$ và hai đường chéo $AC = %s\\text{ cm}, BD = %s\\text{ cm}$ cắt nhau tại $I$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trình bày $3$ bước vẽ hình bình hành $ABCD$ có độ dài hai cạnh $AB = %s\\text{ cm}, BC = %s\\text{ cm}$ bằng thước thẳng và ê ke.\n'
        '\\item Tính độ dài các đoạn $IA, IB$ và chu vi hình bình hành $ABCD$.\n'
        '\\item Lập bảng tính chu vi các tam giác $IAB, IBC, ICD, IDA$ và giải thích vì sao chu vi tam giác $IAB$ bằng chu vi tam giác $ICD$.\n'
        '\\end{enumEX}' % (a, b, ac, bd, tikz, a, b)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các bước vẽ hình bình hành $ABCD$ ($AB = %s\\text{ cm}, BC = %s\\text{ cm}$):\\\\\n'
        '- \\textit{Bước 1:} Vẽ đoạn thẳng $AB = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 2:} Vẽ đường thẳng đi qua $B$ (không trùng $AB$), trên đó lấy điểm $C$ sao cho $BC = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 3:} Vẽ đường thẳng qua $A$ song song với $BC$ và đường thẳng qua $C$ song song với $AB$; giao điểm của chúng là $D$, ta được hình bình hành $ABCD$.\n'
        '\\item Trong hình bình hành $ABCD$, hai đường chéo cắt nhau tại trung điểm $I$ của mỗi đường nên:\\\\\n'
        '$IA = IC = %s : 2 = %s\\text{ (cm)}$ và $IB = ID = %s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi hình bình hành $ABCD$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\item Bảng thống kê chu vi các tam giác:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|c|}\n'
        '\\hline\n'
        'Tam giác & $IAB$ & $IBC$ & $ICD$ & $IDA$ \\\\\n'
        '\\hline\n'
        'Ba cạnh (cm) & $%s; %s; %s$ & $%s; %s; %s$ & $%s; %s; %s$ & $%s; %s; %s$ \\\\\n'
        '\\hline\n'
        'Chu vi (cm) & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Hai tam giác $IAB$ và $ICD$ có chu vi bằng nhau vì $IA = IC$, $IB = ID$ và $AB = CD$ (hai cạnh đối của hình bình hành bằng nhau).\n'
        '\\end{enumEX}' % (
            a, b, a, b,
            ac, m, bd, n, a, b, cv_hbh,
            m, n, a, m, n, b, m, n, a, m, n, b,
            cv_iab, cv_ibc, cv_iab, cv_ibc
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang4_p4_b2_c5_hh6(self):
    # Dạng 4: Hai đường thẳng vuông góc đi qua tâm đối xứng O chia hình vuông thành 4 phần bằng nhau (TikZ)
    a = random.choice([8, 10, 12, 14, 16])
    x = random.choice([2, 3, 4, 5])
    while 2 * x >= a:
        x = 2
    df = a - x
    s_sq = a * a
    s_half = s_sq // 2
    s_quarter = Decimal(s_sq) / Decimal(4)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (3.2,0);\n'
        '\\coordinate (B) at (3.2,3.2);\n'
        '\\coordinate (A) at (0,3.2);\n'
        '\\coordinate (O) at (1.6,1.6);\n'
        '\\coordinate (E) at (1.0,3.2);\n'
        '\\coordinate (F) at (2.2,0);\n'
        '\\coordinate (G) at (3.2,2.2);\n'
        '\\coordinate (H) at (0,1.0);\n'
        '\\fill[black!12] (A)--(E)--(O)--(H)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (E)--(F) (G)--(H);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[above] {$E$};\n'
        '\\fill (F) circle (1pt) node[below] {$F$};\n'
        '\\fill (G) circle (1pt) node[right] {$G$};\n'
        '\\fill (H) circle (1pt) node[left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình vuông $ABCD$ cạnh $%s\\text{ cm}$ có tâm đối xứng $O$. Hai đường thẳng vuông góc với nhau cùng đi qua $O$, trong đó một đường cắt $AB, CD$ tại $E, F$ và đường kia cắt $BC, DA$ tại $G, H$ (như hình vẽ). Biết $AE = %s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao điểm $O$ là tâm đối xứng của toàn bộ hình vẽ và xác định độ dài các đoạn $CF, BG, DH$.\n'
        '\\item Tính diện tích hình thang $AEFD$ và diện tích phần tô xám $AEOH$.\n'
        '\\end{enumEX}'
        % (a, x, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay hình vẽ một nửa vòng ($180^\\circ$) quanh $O$, hình vuông $ABCD$ chồng khít lên chính nó và mỗi đường thẳng $EF, GH$ đều đi qua $O$ nên cũng quay về chính đường thẳng đó. Vậy $O$ là tâm đối xứng của toàn bộ hình vẽ, suy ra $CF = AE = %s\\text{ cm}$ và $DF = BE = %s - %s = %s\\text{ cm}$.\\\\\n'
        'Hơn nữa, khi quay hình vuông một phần tư vòng ($90^\\circ$) quanh tâm $O$ theo chiều kim đồng hồ, $A$ biến thành $B$, $B$ biến thành $C$, $C$ biến thành $D$, $D$ biến thành $A$ và hai đường thẳng vuông góc $EF, GH$ đổi chỗ cho nhau; do đó $4$ mảnh nhỏ quanh $O$ chồng khít lên nhau từng cặp nối tiếp, suy ra $BG = CF = DH = AE = %s\\text{ cm}$.\n'
        '\\item \\textbf{Diện tích hình thang $AEFD$:}\\\\\n'
        'Cách 1 (dùng phép quay nửa vòng quanh $O$): Hình thang $AEFD$ và $CFED$ ($CBEF$) chồng khít lên nhau nên $S_{AEFD} = \\dfrac{S_{ABCD}}{2} = \\dfrac{%s^2}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Cách 2 (dùng công thức hình thang): $S_{AEFD} = \\dfrac{(AE + DF) \\cdot AD}{2} = \\dfrac{(%s + %s) \\cdot %s}{2} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Diện tích phần tô xám $AEOH$:}\\\\\n'
        'Do $4$ tứ giác $AEOH, BGOE, CFOG, DHOF$ chồng khít lên nhau khi quay liên tiếp $90^\\circ$ quanh $O$ nên diện tích mỗi phần bằng $\\dfrac{1}{4}$ diện tích hình vuông $ABCD$:\\\\\n'
        '$S_{AEOH} = \\dfrac{%s}{4} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (x, a, x, df, x, a, s_half, x, df, a, a, a, s_half, s_sq, fmt_num(s_quarter))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

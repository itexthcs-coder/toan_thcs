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

def bt_dang13_p4_b2_c4_hh6(self):
    a_o = random.choice([2, 3, 4])
    dt_o = a_o * a_o
    # MNPQ: 6 o = 6*dt_o; HKRS: hinh binh hanh day 3, cao 2 -> 6 o = 6*dt_o; DEFG: hinh thang vuong day 2, 4?
    # Cho DEFG day 2, 4 va cao 2 (hinh thang vuong): dien tich = 2*2 + (2*2)/2 = 6 o? Hay cho DEFG cao 3, day 1 va 3 -> 1*3 + (2*3)/2 = 6? Cho DEFG cao 2, day 3 va 1 -> 4 o!
    # Check: D(1,1), E(3,1), F(3,3), G(1,2) -> day dung DG=1, EF=2, cao DE=2 -> 1*2 + 1*2/2 = 3 o!
    # Look at B19.pdf page 6 Luyen tap: Q(1,1), P(5,1), N(4,3), M(2,3) -> MNPQ (thang can, 6 o); A(7,1), B(10,1), C(11,3), D(8,3) -> ABCD (binh hanh, 6 o); D_vuong: H(13,1), K(15,1), R(15,3), S(13,2) -> thang vuong day 1 va 2, cao 2 -> 3 o!
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.55, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1, dotted] (0,0) grid (16,4);\n'
        '\\coordinate (Q) at (1,1); \\coordinate (P) at (5,1); \\coordinate (N) at (4,3); \\coordinate (M) at (2,3);\n'
        '\\draw[line width=1pt] (Q)--(P)--(N)--(M)--cycle;\n'
        '\\fill (Q) circle (1pt) node[below left] {$Q$}; \\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$}; \\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\coordinate (A) at (7,1); \\coordinate (B) at (10,1); \\coordinate (C) at (11,3); \\coordinate (D) at (8,3);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\coordinate (H) at (13,1); \\coordinate (K) at (15,1); \\coordinate (R) at (15,3); \\coordinate (S) at (13,2);\n'
        '\\draw[line width=1pt] (H)--(K)--(R)--(S)--cycle;\n'
        '\\fill (H) circle (1pt) node[below left] {$H$}; \\fill (K) circle (1pt) node[below right] {$K$};\n'
        '\\fill (R) circle (1pt) node[above right] {$R$}; \\fill (S) circle (1pt) node[above left] {$S$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Quan sát ba tứ giác $MNPQ$, $ABCD$ và $HKRS$ vẽ trên lưới ô vuông (cạnh mỗi ô vuông nhỏ bằng $%s\\text{ cm}$) như hình dưới đây. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nhận dạng mỗi hình trên (hình nào là hình thang cân, hình bình hành, hình thang vuông) và giải thích ngắn gọn dựa vào ô lưới.\n'
        '\\item Tính diện tích của cả ba tứ giác $MNPQ, ABCD, HKRS$ theo đơn vị ô vuông nhỏ và theo đơn vị $\\text{cm}^2$.\n'
        '\\item So sánh diện tích của ba tứ giác trên.\n'
        '\\end{enumEX}' % (a_o, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dựa vào các đường thẳng trên lưới ô vuông:\\\\\n'
        '- Tứ giác $MNPQ$ có hai đáy $MN // QP$ (dài $2$ và $4$ ô) và hai cạnh bên $MQ, NP$ đối xứng nhau trên lưới nên $MQ = NP$, do đó $MNPQ$ là \\textbf{hình thang cân}.\\\\\n'
        '- Tứ giác $ABCD$ có $AB // DC$ (cùng dài $3$ ô), hai cạnh bên $AD, BC$ cùng đi chéo $1$ ô ngang – $2$ ô dọc nên song song và bằng nhau, do đó $ABCD$ là \\textbf{hình bình hành}.\\\\\n'
        '- Tứ giác $HKRS$ có $HS // KR$ (cùng thẳng đứng dài $1$ và $2$ ô) và $HK$ vuông góc với cả hai đáy nên $HKRS$ là \\textbf{hình thang vuông}.\n'
        '\\item Diện tích mỗi ô vuông nhỏ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Hình $MNPQ$: ở giữa là hình vuông $2 \\times 2$ ($4$ ô), hai bên là hai nửa hình chữ nhật $1 \\times 2$ ($2$ ô). Diện tích bằng $4 + 2 = 6$ ô, tức là $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Hình $ABCD$: cắt phần tam giác bên trái ghép sang phải được hình chữ nhật $3 \\times 2 = 6$ ô, tức là $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Hình $HKRS$: phía dưới là hình chữ nhật $2 \\times 1 = 2$ ô, phía trên là nửa hình chữ nhật $2 \\times 1 = 1$ ô. Diện tích bằng $2 + 1 = 3$ ô, tức là $3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Hình thang cân $MNPQ$ và hình bình hành $ABCD$ có diện tích bằng nhau ($%s\\text{ cm}^2$) và cùng gấp đôi diện tích hình thang vuông $HKRS$ ($%s\\text{ cm}^2$).\n'
        '\\end{enumEX}' % (a_o, a_o, dt_o, dt_o, 6 * dt_o, dt_o, 6 * dt_o, dt_o, 3 * dt_o, 6 * dt_o, 3 * dt_o)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

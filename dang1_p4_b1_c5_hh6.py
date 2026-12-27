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

def bt_dang1_p4_b1_c5_hh6(self):
    # Dạng 1: So sánh trục đối xứng của hình chữ nhật không vuông và hình thoi không vuông (TikZ)
    a = random.choice([8, 10, 12, 14])
    b = random.choice([4, 6])
    while b >= a:
        b = 4
    d1 = random.choice([8, 10, 12])
    d2 = random.choice([4, 6])
    while d2 >= d1:
        d2 = 4

    cv_hcn_1 = 2 * (a + b)
    s_thoi = (d1 * d2) // 2
    s_tg = s_thoi // 4
    # s_tg co the le neu d1*d2 khong chia het cho 8; dung fmt_num!
    s_tg_dec = Decimal(s_thoi) / Decimal(4)
    s_tg_str = fmt_num(s_tg_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (B) at (3.6,2.2);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (1.8,-0.3)--(1.8,2.5);\n'
        '\\draw[line width=0.8pt, dashed] (-0.3,1.1)--(3.9,1.1);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(7.2,1.1)}]\n'
        '\\coordinate (M) at (0,1.3);\n'
        '\\coordinate (N) at (2.0,0);\n'
        '\\coordinate (P) at (0,-1.3);\n'
        '\\coordinate (Q) at (-2.0,0);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (M)--(P) (Q)--(N);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và hình thoi $MNPQ$ có hai đường chéo $MP = %s\\text{ cm}$, $NQ = %s\\text{ cm}$ cắt nhau tại $O$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu các trục đối xứng của mỗi hình trên. Giải thích vì sao đường chéo $AC$ không phải là trục đối xứng của hình chữ nhật $ABCD$, còn đường thẳng đi qua trung điểm của $MN$ và $PQ$ không phải là trục đối xứng của hình thoi $MNPQ$.\n'
        '\\item Tính chu vi hình chữ nhật $ABCD$ và diện tích hình thoi $MNPQ$ theo hai cách khác nhau.\n'
        '\\end{enumEX}'
        % (a, b, d1, d2, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình chữ nhật $ABCD$ ($AB \\neq BC$) có $2$ trục đối xứng là hai đường thẳng đi qua trung điểm các cặp cạnh đối diện ($AB$ và $CD$, $AD$ và $BC$). Khi gấp theo đường chéo $AC$, do $AB = %s\\text{ cm} \\neq BC = %s\\text{ cm}$ nên điểm $B$ không trùng với điểm $D$; do đó $AC$ không phải là trục đối xứng.\\\\\n'
        'Hình thoi $MNPQ$ ($MP \\neq NQ$) có $2$ trục đối xứng là hai đường thẳng chứa hai đường chéo $MP$ và $NQ$. Do hai đường chéo không bằng nhau nên góc giữa hai cạnh không vuông; khi gấp theo đường nối trung điểm của $MN$ và $PQ$, hai góc kề không bằng nhau nên không chồng khít lên nhau.\n'
        '\\item \\textbf{Tính chu vi hình chữ nhật $ABCD$ theo hai cách:}\\\\\n'
        'Cách 1: $C = 2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Cách 2: Gấp đôi theo một trục đối xứng ta có nửa chu vi gồm $1$ cạnh dài và $1$ cạnh ngắn là $%s + %s = %s\\text{ cm}$, nhân đôi được $2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '\\textbf{Tính diện tích hình thoi $MNPQ$ theo hai cách:}\\\\\n'
        'Cách 1 (dùng công thức đường chéo): $S_{MNPQ} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Cách 2 (chia theo hai trục đối xứng): Hai trục $MP, NQ$ chia hình thoi thành $4$ tam giác vuông bằng nhau, mỗi tam giác có hai cạnh góc vuông dài $\\dfrac{%s}{2} = %s\\text{ cm}$ và $\\dfrac{%s}{2} = %s\\text{ cm}$ nên diện tích một tam giác là $%s\\text{ cm}^2$. Vậy $S_{MNPQ} = 4 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (a, b, a, b, cv_hcn_1, a, b, a + b, a + b, cv_hcn_1, d1, d2, s_thoi, d1, fmt_num(Decimal(d1) / 2), d2, fmt_num(Decimal(d2) / 2), s_tg_str, s_tg_str, s_thoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

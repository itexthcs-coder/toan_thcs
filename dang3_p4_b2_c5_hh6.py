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

def bt_dang3_p4_b2_c5_hh6(self):
    # Dạng 3: Hình chữ nhật và hình thoi nối trung điểm bốn cạnh có chung tâm O, tính diện tích theo hai cách (TikZ)
    a = random.choice([8, 10, 12, 14, 16])
    b = random.choice([4, 6])
    while b >= a:
        b = 4
    s_hcn = a * b
    s_thoi = s_hcn // 2
    s_1tamgiac = Decimal(s_hcn) / Decimal(8)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (4.2,2.4);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (2.1,2.4);\n'
        '\\coordinate (N) at (4.2,1.2);\n'
        '\\coordinate (P) at (2.1,0);\n'
        '\\coordinate (Q) at (0,1.2);\n'
        '\\coordinate (O) at (2.1,1.2);\n'
        '\\fill[black!12] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (M)--(P) (N)--(Q);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Gọi $M, N, P, Q$ lần lượt là trung điểm của bốn cạnh $AB, BC, CD, DA$, và $O$ là giao điểm của $MP$ với $NQ$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng tỏ rằng điểm $O$ là tâm đối xứng chung của hình chữ nhật $ABCD$ và tứ giác $MNPQ$, đồng thời nêu các trục đối xứng chung của toàn bộ hình vẽ.\n'
        '\\item Biết $MNPQ$ là hình thoi, hãy tính diện tích hình thoi $MNPQ$ theo hai cách khác nhau.\n'
        '\\end{enumEX}'
        % (a, b, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay hình chữ nhật $ABCD$ một nửa vòng quanh giao điểm $O$ của hai đường trung bình $MP, NQ$: đỉnh $A$ biến thành $C$, $B$ biến thành $D$, $M$ biến thành $P$ và $N$ biến thành $Q$. Do đó cả hình chữ nhật $ABCD$ và tứ giác $MNPQ$ đều chồng khít lên chính nó, tức là cùng nhận $O$ làm tâm đối xứng.\\\\\n'
        'Hai đường thẳng $MP$ và $NQ$ đi qua trung điểm các cặp cạnh đối của hình chữ nhật $ABCD$, đồng thời chứa hai đường chéo của hình thoi $MNPQ$, nên toàn bộ hình vẽ có đúng $2$ trục đối xứng chung là $MP$ và $NQ$.\n'
        '\\item \\textbf{Cách 1 (Dùng công thức diện tích hình thoi):}\\\\\n'
        'Hai đường chéo hình thoi $MNPQ$ có độ dài $MP = BC = %s\\text{ cm}$ và $NQ = AB = %s\\text{ cm}$.\\\\\n'
        'Diện tích hình thoi $MNPQ$ là: $S_{MNPQ} = \\dfrac{MP \\cdot NQ}{2} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Cách 2 (Trừ diện tích bốn tam giác vuông ở bốn góc):}\\\\\n'
        'Diện tích hình chữ nhật $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Bốn tam giác vuông ở bốn góc có hai cạnh góc vuông bằng $\\dfrac{%s}{2} = %s\\text{ cm}$ và $\\dfrac{%s}{2} = %s\\text{ cm}$, nên diện tích mỗi tam giác là $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$.\\\\\n'
        'Diện tích hình thoi $MNPQ$ là: $%s - 4 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (b, a, b, a, s_thoi, a, b, s_hcn, a, fmt_num(Decimal(a) / 2), b, fmt_num(Decimal(b) / 2), fmt_num(Decimal(a) / 2), fmt_num(Decimal(b) / 2), fmt_num(s_1tamgiac), s_hcn, fmt_num(s_1tamgiac), s_thoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

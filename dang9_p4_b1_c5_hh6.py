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

def bt_dang9_p4_b1_c5_hh6(self):
    # Dạng 9: Tứ giác đối xứng qua hai trục vuông góc d1, d2 (tổng-hiệu tìm kích thước + hình thoi nội tiếp, TikZ)
    h = random.choice([2, 3, 4])
    y = random.choice([3, 4, 5])
    x = y + h
    ab = 2 * x
    ad = 2 * y
    cv_abcd = 2 * (ab + ad)
    dt_abcd = ab * ad
    dt_mnpq = dt_abcd // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.9pt, dashed] (0,-2.1)--(0,2.1) node[above] {$d_1$};\n'
        '\\draw[line width=0.9pt, dashed] (-2.9,0)--(2.9,0) node[right] {$d_2$};\n'
        '\\coordinate (A) at (-2.4,1.5);\n'
        '\\coordinate (B) at (2.4,1.5);\n'
        '\\coordinate (C) at (2.4,-1.5);\n'
        '\\coordinate (D) at (-2.4,-1.5);\n'
        '\\coordinate (M) at (0,1.5);\n'
        '\\coordinate (N) at (2.4,0);\n'
        '\\coordinate (P) at (0,-1.5);\n'
        '\\coordinate (Q) at (-2.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (Q) circle (1pt) node[above left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai đường thẳng vuông góc $d_1$ và $d_2$ cắt nhau tại $O$. Điểm $A$ nằm ở góc phần tư phía trên bên trái, cách $d_1$ một khoảng $x\\text{ cm}$ và cách $d_2$ một khoảng $y\\text{ cm}$ ($x > y$). Lấy điểm $B$ đối xứng với $A$ qua $d_1$, điểm $D$ đối xứng với $A$ qua $d_2$ và điểm $C$ đối xứng với $B$ qua $d_2$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao $ABCD$ là hình chữ nhật, chỉ ra tất cả các trục đối xứng của $ABCD$ và cho biết hai đường chéo $AC, BD$ có phải trục đối xứng của $ABCD$ hay không.\n'
        '\\item Biết chu vi hình chữ nhật $ABCD$ bằng $%s\\text{ cm}$ và $x - y = %s\\text{ cm}$. Tìm $x, y$ và tính diện tích hình chữ nhật $ABCD$.\n'
        '\\item Gọi $M, N, P, Q$ lần lượt là giao điểm của $AB, CD$ với $d_1$ và $BC, AD$ với $d_2$. Tứ giác $MNPQ$ là hình gì, có bao nhiêu trục đối xứng và có diện tích bằng bao nhiêu xăng-ti-mét vuông?\n'
        '\\end{enumEX}'
        % (tikz, cv_abcd, h)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $d_1 \\perp d_2$ và các cặp điểm đối xứng nhau qua hai trục vuông góc nên các góc tại $A, B, C, D$ đều là góc vuông ($90^\\circ$), đồng thời $AB = CD = 2x$ và $AD = BC = 2y$. Vậy $ABCD$ là hình chữ nhật.\\\\\n'
        'Vì $x > y$ nên $AB > AD$ (không là hình vuông), do đó $ABCD$ chỉ có $2$ trục đối xứng là $d_1$ và $d_2$; hai đường chéo $AC$ và $BD$ không phải là trục đối xứng.\n'
        '\\item Chu vi hình chữ nhật $ABCD$ là $2(2x + 2y) = 4(x + y) = %s\\text{ cm}$, suy ra tổng $x + y = %s : 4 = %s\\text{ (cm)}$.\\\\\n'
        'Ta có tổng $x + y = %s\\text{ cm}$ và hiệu $x - y = %s\\text{ cm}$.\\\\\n'
        'Suy ra $x = (%s + %s) : 2 = %s\\text{ (cm)}$ và $y = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Kích thước của $ABCD$ là $AB = 2 \\cdot %s = %s\\text{ cm}$ và $AD = 2 \\cdot %s = %s\\text{ cm}$.\\\\\n'
        'Diện tích hình chữ nhật $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Khi gấp theo $d_1$ hoặc $d_2$, bốn cạnh $MN, NP, PQ, QM$ chồng khít lên nhau nên $MNPQ$ có bốn cạnh bằng nhau và hai đường chéo $MP = %s\\text{ cm}$, $NQ = %s\\text{ cm}$ khác độ dài nhau. Vậy $MNPQ$ là hình thoi (không vuông), có $2$ trục đối xứng là $MP$ ($d_1$) và $NQ$ ($d_2$).\\\\\n'
        'Diện tích hình thoi $MNPQ$ là: $S_{MNPQ} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (cv_abcd, cv_abcd, x + y, x + y, h, x + y, h, x, x + y, x, y, x, ab, y, ad, ab, ad, dt_abcd, ad, ab, ad, ab, dt_mnpq)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

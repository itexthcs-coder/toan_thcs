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

def bt_dang11_p4_b2_c5_hh6(self):
    # Dạng 11: Tứ giác MPNQ nội tiếp hình chữ nhật qua hai cặp điểm đối xứng tâm O (TikZ)
    a = random.choice([10, 12, 14, 16])
    b = random.choice([6, 8, 10])
    while b >= a:
        b = 6
    x = random.choice([2, 3, 4])
    y = random.choice([2, 3])
    while x >= a - 1:
        x = 2
    while y >= b - 1:
        y = 2

    s_rect = a * b
    s_pair1 = x * (b - y)
    s_pair2 = (a - x) * y
    s_mpnq = s_rect - s_pair1 - s_pair2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.6);\n'
        '\\coordinate (B) at (4.6,2.6);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (1.4,2.6);\n'
        '\\coordinate (N) at (3.2,0);\n'
        '\\coordinate (P) at (4.6,0.9);\n'
        '\\coordinate (Q) at (0,1.7);\n'
        '\\coordinate (O) at (2.3,1.3);\n'
        '\\fill[black!12] (M)--(P)--(N)--(Q)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(P)--(N)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (M)--(N) (P)--(Q);\n'
        '\\fill (O) circle (1pt) node[above right=1pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\fill (P) circle (1pt) node[right] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và tâm đối xứng $O$. Lấy điểm $M$ trên cạnh $AB$ với $AM = %s\\text{ cm}$ và điểm $N$ trên cạnh $CD$ đối xứng với $M$ qua $O$; lấy điểm $P$ trên cạnh $BC$ với $BP = %s\\text{ cm}$ và điểm $Q$ trên cạnh $DA$ đối xứng với $P$ qua $O$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao điểm $O$ là tâm đối xứng của tứ giác $MPNQ$ và chỉ ra hai cặp tam giác vuông bằng nhau ở bốn góc hình chữ nhật.\n'
        '\\item Tính diện tích phần tô xám $MPNQ$.\n'
        '\\end{enumEX}'
        % (a, b, x, y, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay hình vẽ một nửa vòng ($180^\\circ$) quanh tâm $O$: $A$ đổi chỗ với $C$, $B$ đổi chỗ với $D$, $M$ đổi chỗ với $N$ và $P$ đổi chỗ với $Q$.\\\\\n'
        'Do đó đoạn thẳng $MP$ chồng khít lên $NQ$, đoạn $MQ$ chồng khít lên $NP$, nên tứ giác $MPNQ$ chồng khít lên chính nó, tức nhận $O$ làm tâm đối xứng (và $MPNQ$ là hình bình hành).\\\\\n'
        'Cũng theo phép quay trên: $\\triangle AMQ$ chồng khít lên $\\triangle CNP$ nên có diện tích bằng nhau; $\\triangle MBP$ chồng khít lên $\\triangle NDQ$ nên có diện tích bằng nhau.\n'
        '\\item Ta có $MB = AB - AM = %s - %s = %s\\text{ (cm)}$ và $QA = DA - DQ = BC - BP = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình chữ nhật $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích hai tam giác vuông $\\triangle AMQ$ và $\\triangle CNP$ là: $2 \\cdot \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích hai tam giác vuông $\\triangle MBP$ và $\\triangle NDQ$ là: $2 \\cdot \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Vậy diện tích phần tô xám $MPNQ$ là: $S_{MPNQ} = %s - %s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (a, x, a - x, b, y, b - y, a, b, s_rect, x, b - y, s_pair1, a - x, y, s_pair2, s_rect, s_pair1, s_pair2, s_mpnq)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang11_p4_b2_c4_hh6(self):
    x1 = random.randint(3, 8)
    x2 = random.randint(4, 10)
    y1 = random.randint(3, 7)
    y2 = random.randint(4, 9)
    s1 = x1 * y1
    s2 = x2 * y1
    s3 = x1 * y2
    s4 = x2 * y2
    L = x1 + x2
    W = y1 + y2
    s_tong = L * W
    cv_tong = 2 * (L + W)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.6); \\coordinate (B) at (4.4,2.6);\n'
        '\\coordinate (C) at (4.4,0); \\coordinate (D) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (1.8,0)--(1.8,2.6) (0,1.4)--(4.4,1.4);\n'
        '\\node at (0.9,2.0) {$S_1$}; \\node at (3.1,2.0) {$S_2$};\n'
        '\\node at (0.9,0.7) {$S_3$}; \\node at (3.1,0.7) {$S_4$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Hình chữ nhật $ABCD$ được chia thành $4$ hình chữ nhật nhỏ bằng một đoạn thẳng đứng và một đoạn thẳng ngang (như hình vẽ). Biết hình chữ nhật $S_1$ có hai cạnh là $%s\\text{ cm}$ (ngang) và $%s\\text{ cm}$ (dọc); hình chữ nhật $S_2$ có diện tích $%s\\text{ cm}^2$; hình chữ nhật $S_3$ có diện tích $%s\\text{ cm}^2$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm kích thước các cạnh còn lại của $S_2, S_3$ và kích thước của hình chữ nhật lớn $ABCD$.\n'
        '\\item Tính diện tích hình chữ nhật nhỏ $S_4$ theo hai cách khác nhau.\n'
        '\\item Tính chu vi hình chữ nhật lớn $ABCD$.\n'
        '\\end{enumEX}' % (x1, y1, s2, s3, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình chữ nhật $S_2$ có chung cạnh dọc với $S_1$ dài $%s\\text{ cm}$ nên cạnh ngang của $S_2$ là: $%s : %s = %s\\text{ (cm)}$.\\\\\n'
        'Hình chữ nhật $S_3$ có chung cạnh ngang với $S_1$ dài $%s\\text{ cm}$ nên cạnh dọc của $S_3$ là: $%s : %s = %s\\text{ (cm)}$.\\\\\n'
        'Vậy hình chữ nhật lớn $ABCD$ có chiều ngang là $%s + %s = %s\\text{ (cm)}$ và chiều dọc là $%s + %s = %s\\text{ (cm)}$.\n'
        '\\item \\textbf{Cách 1 (tính trực tiếp qua hai cạnh của $S_4$):}\\\\\n'
        '$S_4$ có cạnh ngang bằng cạnh ngang $S_2$ ($%s\\text{ cm}$) và cạnh dọc bằng cạnh dọc $S_3$ ($%s\\text{ cm}$), nên diện tích là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Cách 2 (lấy diện tích lớn trừ tổng ba hình nhỏ):}\\\\\n'
        'Diện tích hình chữ nhật $ABCD$ là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$; diện tích $S_1$ là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Vậy diện tích $S_4$ là: $%s - (%s + %s + %s) = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Chu vi hình chữ nhật $ABCD$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (
            y1, s2, y1, x2,
            x1, s3, x1, y2,
            x1, x2, L, y1, y2, W,
            x2, y2, x2, y2, s4,
            L, W, s_tong, x1, y1, s1,
            s_tong, s1, s2, s3, s4,
            L, W, cv_tong
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

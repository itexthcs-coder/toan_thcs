# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang1_p4_b1_c10_hh7(self):
    c = random.randint(3, 6)
    b = random.randint(c + 1, c + 5)
    a = random.randint(b + 1, b + 5)
    edge_sum = 4 * (a + b + c)
    sxq = 2 * (a + b) * c
    V = a * b * c

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (D) at (4.8,1.1);\n'
        '\\coordinate (A) at (1.2,1.1);\n'
        '\\coordinate (B1) at (0,2.5);\n'
        '\\coordinate (C1) at (3.6,2.5);\n'
        '\\coordinate (D1) at (4.8,3.6);\n'
        '\\coordinate (A1) at (1.2,3.6);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        "\\fill (A1) circle (1pt) node[above] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[below right] {$C'$};\n"
        "\\fill (D1) circle (1pt) node[above right] {$D'$};\n"
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có chiều dài $AB = %s\\text{ cm}$, chiều rộng $BC = %s\\text{ cm}$ và chiều cao $AA' = %s\\text{ cm}$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Hãy kể tên $8$ đỉnh, $12$ cạnh và $4$ đường chéo của hình hộp chữ nhật $ABCD.A'B'C'D'$.
\\item Tính tổng độ dài tất cả $12$ cạnh, diện tích xung quanh và thể tích của hình hộp chữ nhật đó.
\\end{enumEX}'''
        % (str(a), str(b), str(c), tikz_code)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Các yếu tố của hình hộp chữ nhật $ABCD.A'B'C'D'$ là:
\\begin{itemize}
\\item $8$ đỉnh: $A, B, C, D, A', B', C', D'$.
\\item $12$ cạnh: $AB, BC, CD, DA, A'B', B'C', C'D', D'A', AA', BB', CC', DD'$.
\\item $4$ đường chéo: $AC', BD', CA', DB'$.
\\end{itemize}
\\item Tổng độ dài $12$ cạnh là $4(%s + %s + %s) = 4 \\cdot %s = %s\\text{ cm}$.\\\\
Diện tích xung quanh là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.\\\\
Thể tích của hình hộp chữ nhật là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\end{enumEX}'''
        % (str(a), str(b), str(c), str(a + b + c), str(edge_sum), str(a), str(b), str(c), str(sxq), str(a), str(b), str(c), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

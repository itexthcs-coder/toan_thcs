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

def bt_dang2_p4_b1_c4_hh6(self):
    k = random.randint(2, 10)
    a = 2 * k
    p = 4 * a
    dt_lon = a * a
    dt_nho = k * k
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (D) at (2.8,0);\n'
        '\\coordinate (C) at (2.8,2.8);\n'
        '\\coordinate (B) at (0,2.8);\n'
        '\\coordinate (O) at (1.4,1.4);\n'
        '\\coordinate (M) at (0,1.4);\n'
        '\\coordinate (N) at (1.4,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(C) (B)--(D);\n'
        '\\draw[line width=1pt] (M)--(O)--(N);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
        '\\fill (M) circle (1pt) node[left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình vuông $ABCD$ có chu vi bằng $%s\\text{ cm}$, hai đường chéo cắt nhau tại $O$. Gọi $M, N$ lần lượt là điểm chính giữa (trung điểm) của các cạnh $AB$ và $BC$ sao cho tứ giác $MBNO$ là một hình vuông nhỏ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài cạnh và diện tích của hình vuông $ABCD$.\n'
        '\\item Tính chu vi và diện tích của hình vuông nhỏ $MBNO$.\n'
        '\\item Diện tích hình vuông $ABCD$ gấp bao nhiêu lần diện tích hình vuông nhỏ $MBNO$?\n'
        '\\end{enumEX}' % (p, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Độ dài cạnh của hình vuông $ABCD$ là: $%s : 4 = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình vuông $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Vì $M$ là điểm chính giữa cạnh $AB$ nên $MB = %s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi hình vuông nhỏ $MBNO$ là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình vuông nhỏ $MBNO$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Diện tích hình vuông $ABCD$ gấp diện tích hình vuông $MBNO$ số lần là:\\\\\n'
        '$%s : %s = 4$ (lần).\n'
        '\\end{enumEX}' % (p, a, a, a, dt_lon, a, k, k, 4 * k, k, k, dt_nho, dt_lon, dt_nho)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang18_p4_b3_c3_ds6(self):
    d1 = random.randint(10, 22)
    d2 = random.randint(12, 26)
    s1 = random.randint(15, 28)
    s2 = random.randint(12, 25)
    s3 = random.randint(5, 11)
    coord_a = -d1
    coord_b = d2
    dist_ab = coord_b - coord_a
    coord_c = coord_a + s1 - (s2 - s3)
    dist_bc = abs(coord_b - coord_c)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (-3.5,0)--(3.5,0);\n"
        "\\draw[line width=1pt] (0,-0.1)--(0,0.1);\n"
        "\\fill (-2.2,0) circle (1pt) node[above] {$A$};\n"
        "\\fill (0,0) circle (1pt) node[below] {$O$ ($0$)};\n"
        "\\fill (2.5,0) circle (1pt) node[above] {$B$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Trên một trục số nằm ngang có gốc $O$ và chiều dương hướng từ trái sang phải (như hình vẽ), điểm $A$ nằm bên trái gốc $O$ và cách $O$ một khoảng $%s$ đơn vị, điểm $B$ nằm bên phải gốc $O$ và cách $O$ một khoảng $%s$ đơn vị.\n"
        % (d1, d2) + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết các số nguyên mà hai điểm $A$ và $B$ biểu diễn, rồi tính khoảng cách $AB$ trên trục số.\n"
        "\\item Một rô-bốt xuất phát từ điểm $A$, đi sang phải $%s$ đơn vị, sau đó thực hiện tiếp bước di chuyển biểu diễn bởi $-(%s - %s)$ đơn vị để dừng tại điểm $C$. Áp dụng quy tắc dấu ngoặc để tìm tọa độ điểm $C$ và tính khoảng cách $BC$.\n"
        "\\end{enumEX}"
        % (s1, s2, s3)
    )

    bc_expr = "%s - (%s) = %s" % (coord_b, coord_c, dist_bc) if coord_b >= coord_c else "%s - %s = %s" % (coord_c, coord_b, dist_bc)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $A$ nằm bên trái gốc $O$ một khoảng $%s$ đơn vị nên $A$ biểu diễn số $-%s$.\\\\"
        "Vì $B$ nằm bên phải gốc $O$ một khoảng $%s$ đơn vị nên $B$ biểu diễn số $%s$.\\\\"
        "Khoảng cách $AB = %s - (-%s) = %s + %s = %s$ (đơn vị).\n"
        "\\item Tọa độ điểm $C$ là:\\\\"
        "$C = (-%s) + %s - (%s - %s) = -%s + %s - %s + %s = %s$.\\\\"
        "Khoảng cách giữa $B$ ($%s$) và $C$ ($%s$) là: $%s$ (đơn vị)."
        "\n\\end{enumEX}"
        % (d1, d1, d2, d2, d2, d1, d2, d1, dist_ab,
           d1, s1, s2, s3, d1, s1, s2, s3, coord_c,
           coord_b, coord_c, bc_expr)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

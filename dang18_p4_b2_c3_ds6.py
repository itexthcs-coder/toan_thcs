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

def bt_dang18_p4_b2_c3_ds6(self):
    x1_t1 = random.randint(12, 25)
    x2_t1 = -random.randint(10, 22)
    dist1 = x1_t1 - x2_t1
    s1_back = random.randint(18, 35)
    s2_fwd = random.randint(14, 28)
    x1_t2 = x1_t1 - s1_back
    x2_t2 = x2_t1 + s2_fwd
    dist2 = abs(x1_t2 - x2_t2)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0)--(6,0);\n"
        "\\draw[line width=1pt] (0.5,-0.1)--(0.5,0.1);\n"
        "\\draw[line width=1pt] (2.6,-0.1)--(2.6,0.1);\n"
        "\\draw[line width=1pt] (5.5,-0.1)--(5.5,0.1);\n"
        "\\fill (0.5,0) circle (1pt) node[above] {$A$};\n"
        "\\fill (2.6,0) circle (1pt) node[above] {$C$ ($0$)};\n"
        "\\fill (5.5,0) circle (1pt) node[above] {$B$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        ("Hai xe cùng xuất phát từ điểm $C$ đi về phía $A$ hoặc $B$ dọc theo một con đường thẳng như hình vẽ.\n"
        + tikz +
        "Ta quy ước vị trí $C$ là gốc $0\\text{ km}$, chiều từ $C$ đến $B$ là chiều dương và chiều từ $C$ đến $A$ là chiều âm.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sau $1$ giờ, xe thứ nhất ở vị trí có tọa độ $%s\\text{ km}$ và xe thứ hai ở vị trí có tọa độ $%s\\text{ km}$. Hãy giải thích hướng đi của mỗi xe và tính khoảng cách giữa hai xe lúc đó.\n"
        "\\item Tiếp theo, xe thứ nhất quay đầu đi về phía $A$ thêm $%s\\text{ km}$, còn xe thứ hai đi về phía $B$ thêm $%s\\text{ km}$. Tìm tọa độ mới của mỗi xe và khoảng cách giữa hai xe sau khi di chuyển thêm.\n"
        "\\end{enumEX}")
        % (x1_t1, x2_t1, s1_back, s2_fwd)
    )

    if x1_t2 >= x2_t2:
        dist2_expr = "%s - %s = %s" % (fmt_p(x1_t2), fmt_p(x2_t2), dist2)
    else:
        dist2_expr = "%s - %s = %s" % (fmt_p(x2_t2), fmt_p(x1_t2), dist2)

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Xe thứ nhất ở tọa độ dương $%s\\text{ km}$ nên đi về phía $B$ (chiều dương) được $%s\\text{ km}$; xe thứ hai ở tọa độ âm $%s\\text{ km}$ nên đi về phía $A$ (chiều âm) được $%s\\text{ km}$.\\\\"
        "Khoảng cách giữa hai xe sau $1$ giờ là: $%s - (%s) = %s + %s = %s\\text{ (km)}$.\n"
        "\\item Tính tọa độ mới của mỗi xe:\\\\"
        "- Xe thứ nhất từ $%s$ đi về phía $A$ (chiều âm) thêm $%s\\text{ km}$, tọa độ mới là: $%s - %s = %s\\text{ (km)}$.\\\\"
        "- Xe thứ hai từ $%s$ đi về phía $B$ (chiều dương) thêm $%s\\text{ km}$, tọa độ mới là: $(%s) + %s = %s\\text{ (km)}$.\\\\"
        "Khoảng cách giữa hai xe lúc này là: $%s\\text{ (km)}$.\n"
        "\\end{enumEX}"
        % (x1_t1, x1_t1, x2_t1, -x2_t1, x1_t1, x2_t1, x1_t1, -x2_t1, dist1,
           x1_t1, s1_back, x1_t1, s1_back, x1_t2,
           x2_t1, s2_fwd, x2_t1, s2_fwd, x2_t2,
           dist2_expr)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

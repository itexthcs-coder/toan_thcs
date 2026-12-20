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


def bt_dang3_p4_b1_c1_ds6(self):
    vals = random.sample(range(1, 22), 7)
    a1, a2, c1, c2, b1, b2, out1 = vals
    A_set = sorted([a1, a2, c1, c2])
    B_set = sorted([c1, c2, b1, b2])
    C_set = sorted([c1, c2])
    only_A = sorted([a1, a2])
    union_set = sorted([a1, a2, c1, c2, b1, b2])
    tong_union = sum(union_set)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (1.6,1.1) ellipse (1.6 and 1.0);\n'
        '\\draw[line width=1pt] (3.4,1.1) ellipse (1.6 and 1.0);\n'
        '\\coordinate (A1) at (0.6,1.4);\n'
        '\\coordinate (A2) at (0.7,0.7);\n'
        '\\coordinate (C1) at (2.4,1.4);\n'
        '\\coordinate (C2) at (2.4,0.8);\n'
        '\\coordinate (B1) at (4.0,1.4);\n'
        '\\coordinate (B2) at (3.9,0.7);\n'
        '\\coordinate (O1) at (5.3,1.8);\n'
        '\\fill (A1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (A2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (C1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (C2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (O1) circle (1pt) node[right] {$%s$};\n'
        '\\node[left] at (0,1.1) {$A$};\n'
        '\\node[right] at (5.0,1.1) {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(a1), str(a2), str(c1), str(c2), str(b1), str(b2), str(out1))
    )

    noidungcauhoi = (
        """Quan sát sơ đồ Ven biểu diễn hai tập hợp $A$, $B$ và số $%s$ nằm ngoài cả hai vòng kín trong hình vẽ dưới đây:
%s
\\begin{enumEX}[a)]{1}
\\item Hãy viết các tập hợp $A$, $B$ và tập hợp giao $C = A \\cap B$ bằng cách liệt kê các phần tử.
\\item Chỉ ra các phần tử thuộc $A$ nhưng không thuộc $B$; viết tập hợp $H$ gồm các phần tử thuộc ít nhất một trong hai tập hợp $A$ hoặc $B$ và tính tổng các phần tử của $H$.
\\end{enumEX}"""
        % (str(out1), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Quan sát sơ đồ Ven, ta đọc được:\\\\
$A = \\{%s\\}$;\\\\
$B = \\{%s\\}$;\\\\
Tập hợp giao $C = A \\cap B$ gồm các phần tử chung của $A$ và $B$: $C = \\{%s\\}$.
\\item Các phần tử thuộc $A$ nhưng không thuộc $B$ là $%s$ và $%s$.\\\\
Tập hợp $H$ gồm các phần tử nằm trong $A$ hoặc $B$ (không tính lặp lại phần tử chung và loại phần tử $%s$ ở bên ngoài) là:\\\\
$H = \\{%s\\}$.\\\\
Tổng các phần tử của $H$ là: $%s = %s$.
\\end{enumEX}"""
        % ('; '.join(str(v) for v in A_set),
           '; '.join(str(v) for v in B_set),
           '; '.join(str(v) for v in C_set),
           str(only_A[0]), str(only_A[1]), str(out1),
           '; '.join(str(v) for v in union_set),
           ' + '.join(str(v) for v in union_set), str(tong_union))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

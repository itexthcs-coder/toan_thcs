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

def bt_dang11_p4_b2_c3_ds6(self):
    # Fixed TikZ diagrams with coordinates matching B14 style, no random coordinates!
    # Fig 1: O(0) -> A(-3), then A(-3) -> B(-7) (add -4)
    # Fig 2: A(-5) -> B(-2) (or O(0) -> A(-5) then A(-5) -> C(3), let's draw O->A at -4 then A->B at +6 to get 2)
    step_extra = random.randint(4, 9)
    # On Fig 2, B is at 2. Move left step_extra units -> C = 2 - step_extra
    c_pos = 2 - step_extra
    dist_ac = abs(c_pos - (-4))

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\node[left] at (-7.8,2.2) {a)};\n"
        "\\draw[line width=1pt, ->] (-7.5,2.2)--(2.5,2.2);\n"
        "\\foreach \\x in {-7,-6,-5,-4,-3,-2,-1,0,1} {\n"
        "  \\draw[line width=1pt] (\\x,2.1)--(\\x,2.3);\n"
        "}\n"
        "\\node[below] at (0,2.05) {$0$};\n"
        "\\node[below] at (1,2.05) {$1$};\n"
        "\\node[below] at (-3,2.05) {$-3$};\n"
        "\\node[below] at (-7,2.05) {$-7$};\n"
        "\\draw[line width=1pt, ->] (0,2.7)--(-3,2.7);\n"
        "\\draw[line width=1pt, ->] (-3,3.2)--(-7,3.2);\n"
        "\\draw[line width=1pt, dashed] (0,2.2)--(0,3.2) (-3,2.2)--(-3,3.2) (-7,2.2)--(-7,3.2);\n"
        "\\node[left] at (-7.8,0) {b)};\n"
        "\\draw[line width=1pt, ->] (-7.5,0)--(4.5,0);\n"
        "\\foreach \\x in {-5,-4,-3,-2,-1,0,1,2,3} {\n"
        "  \\draw[line width=1pt] (\\x,-0.1)--(\\x,0.1);\n"
        "}\n"
        "\\node[below] at (0,-0.15) {$0$};\n"
        "\\node[below] at (1,-0.15) {$1$};\n"
        "\\node[below] at (2,-0.15) {$2$};\n"
        "\\node[below] at (-4,-0.15) {$-4$};\n"
        "\\fill (0,0) circle (1pt) node[above right] {$O$};\n"
        "\\fill (-4,0) circle (1pt) node[above left] {$A$};\n"
        "\\fill (2,0) circle (1pt) node[above right] {$B$};\n"
        "\\draw[line width=1pt, ->] (0,0.6)--(-4,0.6);\n"
        "\\draw[line width=1pt, ->] (-4,1.1)--(2,1.1);\n"
        "\\draw[line width=1pt, dashed] (-4,0)--(-4,1.1) (2,0)--(2,1.1);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        ("Quan sát hai trục số mô phỏng phép cộng số nguyên dưới đây (mũi tên dưới thực hiện trước, mũi tên trên thực hiện sau):\n"
        + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Mỗi hình a) và b) mô phỏng phép tính nào? Viết phép tính và kết quả tương ứng.\n"
        "\\item Trên trục số ở hình b), từ điểm $B$ nếu tiếp tục di chuyển sang trái $%s$ đơn vị đến điểm $C$ thì điểm $C$ biểu diễn số nguyên nào? Tính khoảng cách giữa hai điểm $A$ và $C$.\n"
        "\\end{enumEX}")
        % step_extra
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Đọc phép tính từ mỗi hình:\\\\"
        "- Hình a): Từ gốc $0$ di chuyển sang trái $3$ đơn vị đến điểm $-3$, sau đó di chuyển tiếp sang trái $4$ đơn vị đến điểm $-7$. Vậy hình a) mô phỏng phép tính: $(-3) + (-4) = -7$.\\\\"
        "- Hình b): Từ gốc $O$ (điểm $0$) di chuyển sang trái $4$ đơn vị đến điểm $A$ biểu diễn $-4$, sau đó di chuyển sang phải $6$ đơn vị đến điểm $B$ biểu diễn $2$. Vậy hình b) mô phỏng phép tính: $(-4) + 6 = 2$.\n"
        "\\item Từ điểm $B$ (biểu diễn số $2$), di chuyển sang trái $%s$ đơn vị nghĩa là cộng thêm $-%s$ (hay trừ đi $%s$):\\\\"
        "$2 + (-%s) = %s$. Vậy điểm $C$ biểu diễn số $%s$.\\\\"
        "Điểm $A$ biểu diễn $-4$, điểm $C$ biểu diễn $%s$. Khoảng cách giữa hai điểm $A$ và $C$ trên trục số là hiệu giữa số lớn hơn và số nhỏ hơn:\\\\"
        "$%s$.\n"
        "\\end{enumEX}"
        % (step_extra, step_extra, step_extra, step_extra, c_pos, c_pos, c_pos,
           ("%s - (-4) = %s + 4 = %s" % (c_pos, c_pos, dist_ac) if c_pos >= -4 else "-4 - (%s) = -4 + %s = %s" % (c_pos, -c_pos, dist_ac)))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

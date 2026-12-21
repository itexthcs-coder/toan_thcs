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

def bt_dang16_p4_b2_c3_ds6(self):
    d1 = random.randint(90, 180)
    d2 = random.randint(40, 85)
    d3 = random.randint(30, 75)
    pos_b = -d1 - d2
    pos_c = pos_b + d3
    h_heli = random.randint(150, 320)
    dist_hc = h_heli - pos_c

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-3.4)--(0,2.8) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-2.2,0)--(2.2,0);\n"
        "\\node[right] at (0.3,0.2) {Mực nước biển ($0$)};\n"
        "\\fill (0,0) circle (1pt) node[left] {$O$};\n"
        "\\fill (0,2.0) circle (1pt) node[left] {Trực thăng};\n"
        "\\fill (0,-1.3) circle (1pt) node[left] {$A$};\n"
        "\\fill (0,-2.8) circle (1pt) node[left] {$B$};\n"
        "\\fill (0,-2.0) circle (1pt) node[left] {$C$};\n"
        "\\draw[line width=1pt, ->] (0.5,0)--(0.5,-1.3);\n"
        "\\draw[line width=1pt, ->] (0.5,-1.3)--(0.5,-2.8);\n"
        "\\draw[line width=1pt, ->] (-0.8,-2.8)--(-0.8,-2.0);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        ("Quy ước mực nước biển có độ cao $0\\text{ m}$, độ cao dưới mực nước biển được biểu diễn bằng số nguyên âm (như minh họa trên trục thẳng đứng dưới đây).\n"
        + tikz +
        "Một chiếc tàu ngầm xuất phát từ mực nước biển ($O$), lặn xuống điểm $A$ có độ cao $-%s\\text{ m}$. Sau đó tàu tiếp tục lặn xuống thêm $%s\\text{ m}$ đến điểm $B$, rồi nổi lên $%s\\text{ m}$ đến điểm $C$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết phép tính và xác định độ cao của tàu ngầm tại điểm $B$ và điểm $C$.\n"
        "\\item Cùng lúc tàu ở vị trí $C$, một máy bay trực thăng bay thẳng phía trên ở độ cao $%s\\text{ m}$ so với mực nước biển. Tính khoảng cách theo phương thẳng đứng giữa máy bay trực thăng và tàu ngầm.\n"
        "\\end{enumEX}")
        % (d1, d2, d3, h_heli)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Độ cao tại các vị trí của tàu ngầm là:\\\\"
        "- Từ điểm $A$ ($-%s\\text{ m}$) lặn xuống thêm $%s\\text{ m}$ (tức là cộng thêm $-%s\\text{ m}$), độ cao tại $B$ là: $(-%s) + (-%s) = %s\\text{ (m)}$.\\\\"
        "- Từ điểm $B$ ($%s\\text{ m}$) nổi lên $%s\\text{ m}$, độ cao tại $C$ là: $(%s) + %s = %s\\text{ (m)}$.\n"
        "\\item Khoảng cách theo phương thẳng đứng giữa máy bay trực thăng (ở độ cao $+%s\\text{ m}$) và tàu ngầm tại $C$ (ở độ cao $%s\\text{ m}$) là:\\\\"
        "$%s - (%s) = %s + %s = %s\\text{ (m)}$.\n"
        "\\end{enumEX}"
        % (d1, d2, d2, d1, d2, pos_b,
           pos_b, d3, pos_b, d3, pos_c,
           h_heli, pos_c, h_heli, pos_c, h_heli, -pos_c, dist_hc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

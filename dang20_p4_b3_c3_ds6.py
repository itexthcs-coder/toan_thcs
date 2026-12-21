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

def bt_dang20_p4_b3_c3_ds6(self):
    h1 = random.randint(120, 260)
    d1 = random.randint(80, 160)
    u1 = random.randint(50, 110)
    d2 = random.randint(15, 45)
    sub_end = -h1 - (d1 - (u1 - d2))

    h2 = random.randint(180, 350)
    u2 = random.randint(70, 140)
    d3 = random.randint(25, 65)
    bal_end = h2 + (u2 - d3)
    dist = bal_end - sub_end

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-2.6)--(0,2.8) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-2.0,0)--(2.0,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mực nước biển ($0$)};\n"
        "\\fill (0,1.9) circle (1pt) node[left] {Khinh khí cầu};\n"
        "\\fill (0,-1.8) circle (1pt) node[left] {Tàu ngầm};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Quy ước mực nước biển có độ cao $0\\text{ m}$. Một tàu ngầm đang ở độ cao $-%s\\text{ m}$ thực hiện chuỗi điều chỉnh độ sâu cho kết quả độ cao mới (m) là $A = (-%s) - [%s - (%s - %s)]$. Cùng lúc đó, một khinh khí cầu ở độ cao $+%s\\text{ m}$ điều chỉnh độ cao theo biểu thức $B = %s + (%s - %s)$.\n"
        % (h1, h1, d1, u1, d2, h2, h2, u2, d3) + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc dấu ngoặc để tính độ cao mới $A$ của tàu ngầm và $B$ của khinh khí cầu.\n"
        "\\item Tính khoảng cách theo phương thẳng đứng giữa khinh khí cầu và tàu ngầm ở hai vị trí mới này.\n"
        "\\end{enumEX}"
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính độ cao mới:\\\\"
        "- Tàu ngầm: $A = -%s - [%s - %s + %s] = -%s - %s + %s - %s = %s\\text{ (m)}$.\\\\"
        "- Khinh khí cầu: $B = %s + %s - %s = %s\\text{ (m)}$.\n"
        "\\item Khoảng cách theo phương thẳng đứng giữa khinh khí cầu và tàu ngầm ở hai vị trí mới là:\\\\"
        "$B - A = %s - (%s) = %s + %s = %s\\text{ (m)}$."
        "\n\\end{enumEX}"
        % (h1, d1, u1, d2, h1, d1, u1, d2, sub_end,
           h2, u2, d3, bal_end,
           bal_end, sub_end, bal_end, -sub_end, dist)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

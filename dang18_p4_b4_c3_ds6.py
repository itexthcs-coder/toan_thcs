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

def bt_dang18_p4_b4_c3_ds6(self):
    h1 = random.randint(80, 160)
    m1 = random.randint(5, 9)
    v1 = random.randint(15, 25)
    sub_end = -h1 + m1 * (-v1)

    h2 = random.randint(250, 420)
    m2 = random.randint(4, 8)
    v2 = random.randint(12, 22)
    bal_end = h2 + m2 * (-v2)
    dist_init = h2 - (-h1)
    dist_end = bal_end - sub_end

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-2.4)--(0,2.6) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(1.8,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mực nước biển ($0$)};\n"
        "\\fill (0,1.8) circle (1pt) node[left] {Khinh khí cầu};\n"
        "\\fill (0,-1.6) circle (1pt) node[left] {Tàu ngầm};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Quy ước mực nước biển có độ cao $0\\text{ m}$ (như minh họa trên trục thẳng đứng dưới đây).\n"
        + tikz +
        "Tại thời điểm bắt đầu quan sát, một tàu ngầm ở độ cao $-%s\\text{ m}$ và một khinh khí cầu ở độ cao $+%s\\text{ m}$. Tàu ngầm lặn xuống trong $%s$ phút, mỗi phút độ cao thay đổi $-%s\\text{ m}$; cùng lúc đó khinh khí cầu hạ độ cao trong $%s$ phút, mỗi phút độ cao thay đổi $-%s\\text{ m}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Dùng phép nhân số nguyên để tính độ cao mới của tàu ngầm và khinh khí cầu sau hành trình trên.\n"
        "\\item Tính khoảng cách theo phương thẳng đứng giữa khinh khí cầu và tàu ngầm lúc đầu và lúc sau.\n"
        "\\end{enumEX}"
        % (h1, h2, m1, v1, m2, v2)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Độ cao mới của từng phương tiện là:\\\\"
        "- Tàu ngầm: $(-%s) + %s \\cdot (-%s) = -%s - %s = %s\\text{ (m)}$.\\\\"
        "- Khinh khí cầu: $%s + %s \\cdot (-%s) = %s - %s = %s\\text{ (m)}$.\n"
        "\\item Khoảng cách theo phương thẳng đứng giữa hai phương tiện:\\\\"
        "- Lúc đầu: $%s - (-%s) = %s + %s = %s\\text{ (m)}$.\\\\"
        "- Lúc sau: $%s - (%s) = %s + %s = %s\\text{ (m)}$."
        "\n\\end{enumEX}"
        % (h1, m1, v1, h1, m1 * v1, sub_end,
           h2, m2, v2, h2, m2 * v2, bal_end,
           h2, h1, h2, h1, dist_init,
           bal_end, sub_end, bal_end, -sub_end, dist_end)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

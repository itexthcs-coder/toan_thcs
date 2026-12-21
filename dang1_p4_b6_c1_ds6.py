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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang1_p4_b6_c1_ds6(self):
    c1, m1 = random.choice([(3, 4), (4, 3), (5, 3)])
    v1 = c1 ** m1
    c2, m2 = random.choice([(2, 6), (2, 7), (3, 5)])
    v2 = c2 ** m2
    c3, m3 = random.choice([(5, 4), (4, 4), (6, 3)])
    v3 = c3 ** m3

    d4 = random.randint(2, 7)
    d3 = random.randint(1, 8)
    d1 = random.randint(3, 9)
    d0 = random.randint(2, 8)
    num = d4 * 10000 + d3 * 1000 + d1 * 10 + d0

    noidungcauhoi = (
        """Thực hiện các yêu cầu sau:
\\begin{enumEX}[a)]{1}
\\item Hoàn thành bảng lũy thừa sau vào bài làm:
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Lũy thừa & Cơ số & Số mũ & Giá trị của lũy thừa \\\\
\\hline
$%s^{%s}$ & ? & ? & ? \\\\
\\hline
? & $%s$ & $%s$ & ? \\\\
\\hline
? & $%s$ & ? & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\item Biểu diễn số $%s$ thành tổng giá trị các chữ số của nó bằng cách dùng các lũy thừa của $10$.
\\end{enumEX}"""
        % (c1, m1, c2, m2, c3, v3, fmt_int_space(num))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Bảng lũy thừa hoàn chỉnh là:
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Lũy thừa & Cơ số & Số mũ & Giá trị của lũy thừa \\\\
\\hline
$%s^{%s}$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
$%s^{%s}$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
$%s^{%s}$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\item Biểu diễn theo các lũy thừa của $10$:\\\\
$%s = %s \\cdot 10^4 + %s \\cdot 10^3 + %s \\cdot 10 + %s$.
\\end{enumEX}"""
        % (
            c1, m1, c1, m1, v1,
            c2, m2, c2, m2, v2,
            c3, m3, c3, m3, v3,
            fmt_int_space(num), d4, d3, d1, d0,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang5_p4_b5_c3_ds6(self):
    cases = [
        (15, 1, -5, -4),
        (15, 3, -5, -2),
        (18, 3, -9, -6),
        (20, 2, -10, -8),
        (24, 3, -8, -5),
        (30, 5, -6, -1)
    ]
    n, u1, u2, s_sum = random.choice(cases)
    pos_d = [d for d in range(1, n + 1) if n % d == 0]
    all_d = sorted([-d for d in pos_d] + pos_d)

    noidungcauhoi = (
        "Cho số nguyên $%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Liệt kê tất cả các ước nguyên của $%s$ rồi tìm hai ước của $%s$ có tổng bằng $%s$.\n"
        "\\item Với hai ước $a, b$ ($a > b$) vừa tìm được, hãy tính tích $a \\cdot b$ và hiệu $a - b$.\n"
        "\\end{enumEX}"
        % (n, n, n, s_sum)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tất cả các ước nguyên của $%s$ là: $\\{%s\\}$.\\\\"
        "Thử chọn các cặp có tổng bằng $%s$, ta tìm được duy nhất cặp hai ước là $%s$ và $%s$ (vì $%s + (%s) = %s$).\n"
        "\\item Với $a = %s$ và $b = %s$ ($%s > %s$), ta có:\\\\"
        "$a \\cdot b = %s \\cdot (%s) = %s$;\\\\"
        "$a - b = %s - (%s) = %s$."
        "\n\\end{enumEX}"
        % (n, "; ".join(str(v) for v in all_d),
           s_sum, u1, u2, u1, u2, s_sum,
           u1, u2, u1, u2,
           u1, u2, u1 * u2, u1, u2, u1 - u2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

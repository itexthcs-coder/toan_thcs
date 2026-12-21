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

def bt_dang8_p4_b3_c3_ds6(self):
    a = random.randint(60, 130)
    b = random.randint(35, 85)
    c = random.randint(15, 45)
    d = random.randint(-30, 50)
    k1 = a - b + c
    x1 = d - k1

    m = random.randint(12, 38)
    n = random.randint(25, 65)
    p = random.randint(10, 30)
    q = random.randint(20, 55)
    r = random.randint(8, 28)
    # (x - m) - (n - p) = (-q) - (-r) => x - m - n + p = -q + r => x - (m + n - p) = -q + r
    left_c = -m - n + p
    rhs2 = -q + r
    x2 = rhs2 - left_c

    noidungcauhoi = (
        "Tìm số nguyên $x$, biết:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $%s - [%s - (x + %s)] = %s$;\n"
        "\\item $(x - %s) - (%s - %s) = (-%s) - (-%s)$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, m, n, p, q, r)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc tròn rồi đến ngoặc vuông ở vế trái:\\\\"
        "$%s - [%s - x - %s] = %s \\Rightarrow %s - %s + x + %s = %s$\\\\"
        "$\\Rightarrow (%s - %s + %s) + x = %s \\Rightarrow %s + x = %s$.\\\\"
        "Suy ra $x = %s - %s = %s$.\n"
        "\\item Bỏ dấu ngoặc ở cả hai vế:\\\\"
        "$x - %s - %s + %s = -%s + %s \\Rightarrow x + (%s) = %s$.\\\\"
        "Suy ra $x = %s - (%s) = %s$."
        "\n\\end{enumEX}"
        % (a, b, c, d, a, b, c, d,
           a, b, c, d, k1, d, d, fmt_p(k1), x1,
           m, n, p, q, r, left_c, rhs2, rhs2, left_c, x2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

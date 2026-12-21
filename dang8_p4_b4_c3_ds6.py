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

def bt_dang8_p4_b4_c3_ds6(self):
    a = random.randint(3, 9)
    b = random.randint(4, 15)
    u = random.choice([-9, -7, -6, -4, 4, 6, 7, 9])
    c = (-a) * u
    x1 = b + u

    m = random.randint(11, 22)
    n = random.randint(4, 9)
    diff_mn = m - n
    v = random.choice([-8, -6, -5, -3, 3, 5, 6, 8])
    p = diff_mn * v
    x2 = v - 1

    noidungcauhoi = (
        "Tìm số nguyên $x$, biết:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $(-%s) \\cdot (x - %s) = %s$;\n"
        "\\item $%s \\cdot (x + 1) - %s \\cdot (x + 1) = %s$.\n"
        "\\end{enumEX}"
        % (a, b, c, m, n, p)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $(-%s) \\cdot (%s) = %s$ nên $x - %s = %s$.\\\\"
        "Suy ra $x = %s + %s = %s$.\n"
        "\\item Đặt thừa số chung $(x + 1)$ ở vế trái:\\\\"
        "$(%s - %s) \\cdot (x + 1) = %s \\Rightarrow %s \\cdot (x + 1) = %s$.\\\\"
        "Vì $%s \\cdot (%s) = %s$ nên $x + 1 = %s \\Rightarrow x = %s - 1 = %s$."
        "\n\\end{enumEX}"
        % (a, u, c, b, u, u, b, x1,
           m, n, p, diff_mn, p, diff_mn, v, p, v, v, x2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

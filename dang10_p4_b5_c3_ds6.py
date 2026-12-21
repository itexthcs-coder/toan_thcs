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

def bt_dang10_p4_b5_c3_ds6(self):
    u = random.choice([-6, -5, -4, -3, 3, 4, 5, 6])
    q1 = random.choice([-7, -5, -4, 4, 5, 7])
    a_abs = abs(u * q1)
    diff_xb = (-a_abs) // q1
    b = random.randint(4, 12)
    x1 = b + diff_xb
    c = random.randint(6, 18)
    d = q1 + c

    p = random.choice([3, 4, 5])
    q2 = random.choice([-8, -6, -5, 5, 6, 8])
    m = random.choice([2, 3, 4])
    x2 = random.choice([-6, -5, -4, -3, 3, 4, 5, 6])
    # (m*x - n) : (-p) = q2 => m*x - n = (-p)*q2 => n = m*x - (-p)*q2
    prod_pq = (-p) * q2
    n = m * x2 - prod_pq
    n_expr = "- %s" % n if n >= 0 else "+ %s" % (-n)

    noidungcauhoi = (
        "Tìm số nguyên $x$, biết:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $(-%s) : (x - %s) + %s = %s$;\n"
        "\\item $(%sx %s) : (-%s) = %s$.\n"
        "\\end{enumEX}"
        % (a_abs, b, c, d, m, n_expr, p, q2)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có $(-%s) : (x - %s) = %s - %s = %s$.\\\\"
        "Suy ra $x - %s = (-%s) : %s = %s$.\\\\"
        "Do đó $x = %s + %s = %s$.\n"
        "\\item Từ $(%sx %s) : (-%s) = %s$, suy ra:\\\\"
        "$%sx %s = %s \\cdot (-%s) = %s$.\\\\"
        "Khi đó $%sx = %s %s = %s$.\\\\"
        "Vậy $x = %s : %s = %s$."
        "\n\\end{enumEX}"
        % (a_abs, b, d, c, q1, b, a_abs, fmt_p(q1), diff_xb, diff_xb, b, x1,
           m, n_expr, p, q2, m, n_expr, fmt_p(q2), p, prod_pq,
           m, fmt_p(prod_pq), ("+ %s" % n if n >= 0 else "- %s" % (-n)), m * x2,
           fmt_p(m * x2), m, x2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

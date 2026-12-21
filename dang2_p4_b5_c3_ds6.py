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

def bt_dang2_p4_b5_c3_ds6(self):
    b1 = random.choice([12, 15, 16])
    q1 = random.randint(21, 38)
    a1 = b1 * q1
    b2 = random.choice([11, 13, 14])
    q2 = random.randint(15, 29)
    a2 = b2 * q2
    b3 = random.choice([12, 15, 18])
    q3 = random.randint(18, 32)
    a3 = b3 * q3
    val_a = (-q1) + (-q2) + q3

    c = random.choice([2, 3, 4])
    q = random.randint(6, 14)
    n = random.randint(12, 26)
    m = n + c * q
    r = random.randint(25, 45)
    s = random.randint(10, 22)
    t = random.choice([4, 5, 6])
    val_b = (-q) + (r - s) * t

    noidungcauhoi = (
        "Thực hiện các phép tính sau:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $A = (-%s) : %s + %s : (-%s) + (-%s) : (-%s)$;\n"
        "\\item $B = (%s - %s) : (-%s) + (%s - %s) \\cdot %s$.\n"
        "\\end{enumEX}"
        % (a1, b1, a2, b2, a3, b3, m, n, c, r, s, t)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính từng phép chia trước rồi cộng các kết quả:\\\\"
        "$A = (-%s) + (-%s) + %s = (%s) + %s = %s$.\n"
        "\\item Thực hiện trong ngoặc trước, rồi chia, nhân và cộng:\\\\"
        "$B = %s : (-%s) + %s \\cdot %s = (-%s) + %s = %s$."
        "\n\\end{enumEX}"
        % (q1, q2, q3, -q1 - q2, q3, val_a,
           m - n, c, r - s, t, q, (r - s) * t, val_b)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

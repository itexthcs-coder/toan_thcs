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

def bt_dang5_p4_b4_c3_ds6(self):
    a = random.choice([4, 5, 6, 7, 8])
    m = random.randint(120, 280)
    n = random.randint(1100, 2900)
    p_val = a * m

    b = random.choice([3, 4, 5, 6, 9])
    c = random.randint(14, 38)
    d = random.randint(110, 180)
    q_val = b * d

    noidungcauhoi = (
        "Tính một cách hợp lí giá trị của các biểu thức sau:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $P = %s \\cdot (%s + %s) + %s \\cdot (-%s)$ và $Q = (-%s) \\cdot (-%s) + %s \\cdot (%s - %s)$.\n"
        "\\item Tính hiệu $P - Q$ và cho biết hiệu đó là số âm hay số dương.\n"
        "\\end{enumEX}"
        % (a, m, n, a, n, b, c, b, d, c)
    )

    diff_pq = p_val - q_val
    sign_desc = "số nguyên dương" if diff_pq > 0 else ("số nguyên âm" if diff_pq < 0 else "số $0$")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Đặt thừa số chung:\\\\"
        "$P = %s \\cdot [(%s + %s) + (-%s)] = %s \\cdot %s = %s$.\\\\"
        "Biến đổi $(-%s) \\cdot (-%s) = %s \\cdot %s$ trong $Q$:\\\\"
        "$Q = %s \\cdot %s + %s \\cdot (%s - %s) = %s \\cdot (%s + %s - %s) = %s \\cdot %s = %s$.\n"
        "\\item Hiệu $P - Q = %s - %s = %s$. Vậy hiệu đó là %s."
        "\n\\end{enumEX}"
        % (a, m, n, n, a, m, p_val,
           b, c, b, c,
           b, c, b, d, c, b, c, d, c, b, d, q_val,
           p_val, q_val, diff_pq, sign_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang6_p4_b4_c3_ds6(self):
    a = random.choice([6, 7, 8, 9])
    b = random.randint(55, 78)
    c = 101 - b
    s_val = -a * 100

    d = random.choice([19, 23, 27, 31])
    e = random.randint(12, 26)
    f = random.randint(1, 9)
    k_num = 1000 + e - f
    t_val = -d * 1000

    noidungcauhoi = (
        "Áp dụng tính chất phân phối của phép nhân, hãy tính hợp lí giá trị hai biểu thức sau:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $S = (-%s) \\cdot %s + %s \\cdot (-%s) - (-%s)$;\n"
        "\\item $T = (-%s) \\cdot %s - %s \\cdot (-%s) + %s \\cdot (-%s)$.\n"
        "\\end{enumEX}"
        % (a, b, a, c, a, d, k_num, d, e, d, f)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết $%s \\cdot (-%s) = (-%s) \\cdot %s$ và $-(-%s) = (-%s) \\cdot (-1)$, rồi đặt thừa số chung $-%s$:\\\\"
        "$S = (-%s) \\cdot (%s + %s - 1) = (-%s) \\cdot 100 = %s$.\n"
        "\\item Đưa về chung thừa số $-%s$ (với $-%s \\cdot (-%s) = (-%s) \\cdot (-%s)$ và $%s \\cdot (-%s) = (-%s) \\cdot %s$):\\\\"
        "$T = (-%s) \\cdot (%s - %s + %s) = (-%s) \\cdot 1000 = %s$.\\\\"
        "(Ngoài ra $S - T = %s - (%s) = %s$)."
        "\n\\end{enumEX}"
        % (a, c, a, c, a, a, a, a, b, c, a, s_val,
           d, d, e, d, e, d, f, d, f,
           d, k_num, e, f, d, t_val,
           s_val, t_val, s_val - t_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

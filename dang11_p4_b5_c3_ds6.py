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

def bt_dang11_p4_b5_c3_ds6(self):
    a = random.choice([13, 17, 19, 23])
    b = random.randint(25, 45)
    c = 100 - b
    d = random.randint(12, 35)
    # A = a*[b - (-c)] + d*(-a) = a*(100 - d)
    a_val = a * (100 - d)

    x1 = random.choice([15, 25, 35])
    k = random.randint(120, 260)
    # B = x1*(-k) + x1*(k - 4) = -4*x1
    b_val = -4 * x1
    diff_ab = a_val - b_val

    noidungcauhoi = (
        "Cho hai biểu thức:\\\\"
        "$A = %s \\cdot [%s - (-%s)] + %s \\cdot (-%s)$;\\\\"
        "$B = %s \\cdot (-%s) + %s \\cdot (%s - 4)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng tính chất phân phối của phép nhân để tính hợp lí giá trị của $A$ và $B$.\n"
        "\\item Tính hiệu $A - B$ và kiểm tra xem $A - B$ có chia hết cho $2$, $3$, $5$ hay không.\n"
        "\\end{enumEX}"
        % (a, b, c, d, a, x1, k, x1, k)
    )
    divs_ok = [str(p) for p in (2, 3, 5) if diff_ab % p == 0]
    divs_no = [str(p) for p in (2, 3, 5) if diff_ab % p != 0]
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính hợp lí $A$ và $B$:\\\\"
        "$A = %s \\cdot (%s + %s) - %s \\cdot %s = %s \\cdot 100 - %s \\cdot %s = %s \\cdot (100 - %s) = %s \\cdot %s = %s$.\\\\"
        "$B = %s \\cdot [(-%s) + %s - 4] = %s \\cdot (-4) = %s$.\n"
        "\\item Hiệu $A - B = %s - (%s) = %s$.\\\\"
        "Kiểm tra tính chia hết: %s%s."
        "\n\\end{enumEX}"
        % (a, b, c, a, d, a, a, d, a, d, a, 100 - d, a_val,
           x1, k, k, x1, b_val,
           a_val, b_val, diff_ab,
           ("số $%s$ chia hết cho " % diff_ab + "; ".join(divs_ok)) if divs_ok else "",
           ((" và không chia hết cho " if divs_ok else "số $%s$ không chia hết cho " % diff_ab) + "; ".join(divs_no)) if divs_no else "")
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

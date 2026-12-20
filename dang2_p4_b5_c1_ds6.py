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

def bt_dang2_p4_b5_c1_ds6(self):
    k1 = random.choice([3, 6, 7, 9])
    a1 = 4 * k1
    m1 = random.randint(13, 39)
    while m1 % 10 == 0:
        m1 += 1
    ans1 = 100 * k1 * m1

    a2 = random.randint(24, 78)
    b2 = random.choice([99, 101])
    ans2 = a2 * b2

    noidungcauhoi = (
        """Tính nhẩm một cách hợp lí (trình bày rõ các bước biến đổi):
\\begin{enumEX}[a)]{1}
\\item $A = %s \\cdot 25 \\cdot %s$;
\\item $B = %s \\cdot %s$.
\\end{enumEX}"""
        % (a1, m1, a2, b2)
    )

    if b2 == 101:
        b_steps = "$B = %s \\cdot (100 + 1) = %s \\cdot 100 + %s \\cdot 1 = %s + %s = %s$." % (a2, a2, a2, fmt_int_space(a2 * 100), a2, fmt_int_space(ans2))
    else:
        b_steps = "$B = %s \\cdot (100 - 1) = %s \\cdot 100 - %s \\cdot 1 = %s - %s = %s$." % (a2, a2, a2, fmt_int_space(a2 * 100), a2, fmt_int_space(ans2))

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tách $%s = %s \\cdot 4$ rồi áp dụng tính chất giao hoán, kết hợp:\\\\
$A = (%s \\cdot 4) \\cdot 25 \\cdot %s = (%s \\cdot %s) \\cdot (4 \\cdot 25) = %s \\cdot 100 = %s$.
\\item Áp dụng tính chất phân phối của phép nhân:\\\\
%s
\\end{enumEX}"""
        % (a1, k1, k1, m1, k1, m1, k1 * m1, fmt_int_space(ans1), b_steps)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

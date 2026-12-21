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

def bt_dang2_p4_b2_c3_ds6(self):
    p1 = random.randint(120, 380)
    p2 = random.randint(45, 95)
    m = random.choice([-85, -75, -65, -45, -35])
    a_val = m

    x1 = random.choice([-173, -264, -358, -427])
    x2 = random.choice([-127, -236, -342, -473])
    while (x1 + x2) % 100 != 0:
        x2 -= 1
    y1 = random.randint(310, 580)
    y2 = -100 - y1
    b_val = x1 + x2 + y1 - (-y2)
    diff_ab = a_val - b_val

    noidungcauhoi = (
        "Cho hai biểu thức sau:\\\\"
        "$A = %s + %s + %s + %s + %s$;\\\\"
        "$B = %s + %s - %s + %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sử dụng tính chất giao hoán và kết hợp của phép cộng số nguyên để tính hợp lí giá trị của $A$ và $B$.\n"
        "\\item Tính hiệu $A - B$ và cho biết kết quả là số nguyên âm hay số nguyên dương.\n"
        "\\end{enumEX}"
        % (p1, fmt_p(-p2), fmt_p(m), fmt_p(-p1), p2,
           fmt_p(x1), y1, fmt_p(-y2), fmt_p(x2))
    )

    sign_desc = "số nguyên dương" if diff_ab > 0 else ("số nguyên âm" if diff_ab < 0 else "số $0$")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính hợp lí từng biểu thức:\\\\"
        "$A = [%s + (%s)] + [(%s) + %s] + (%s) = 0 + 0 + (%s) = %s$.\\\\"
        "Với $B$, đưa phép trừ về phép cộng với số đối rồi nhóm hợp lí:\\\\"
        "$B = %s + %s + (%s) + %s = [%s + (%s)] + [%s + (%s)] = (%s) + (%s) = %s$.\n"
        "\\item Hiệu $A - B = %s - %s = %s + %s = %s$.\\\\"
        "Vì $%s$, nên kết quả $A - B$ là %s.\n"
        "\\end{enumEX}"
        % (p1, -p1, -p2, p2, m, m, a_val,
           fmt_p(x1), y1, fmt_p(y2), fmt_p(x2),
           fmt_p(x1), x2, y1, y2, x1 + x2, y1 + y2, b_val,
           fmt_p(a_val), fmt_p(b_val), fmt_p(a_val), fmt_p(-b_val), diff_ab,
           ("%s > 0" % diff_ab if diff_ab > 0 else ("%s < 0" % diff_ab if diff_ab < 0 else "0 = 0")),
           sign_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

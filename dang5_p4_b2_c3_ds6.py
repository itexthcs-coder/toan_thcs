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

def bt_dang5_p4_b2_c3_ds6(self):
    a = random.randint(15, 45)
    b = random.randint(20, 60)
    c = random.randint(12, 48)
    d = random.randint(10, 35)
    const_val = -a + b + c + d
    x0 = -random.randint(25, 85)
    a_x0 = x0 + (-a) + b
    b_x0 = (-x0) + c - (-d)

    noidungcauhoi = (
        "Cho hai biểu thức $A = x + (-%s) + %s$ và $B = (-x) + %s - (-%s)$ với $x \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy tính tổng $A + B$ và giải thích vì sao giá trị của $A + B$ không phụ thuộc vào giá trị của $x$.\n"
        "\\item Với $x = %s$, hãy tính riêng giá trị của $A$, $B$ rồi kiểm tra lại kết quả $A + B$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, x0)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có $B = (-x) + %s - (-%s) = (-x) + %s + %s$.\\\\"
        "Áp dụng tính chất giao hoán và kết hợp của phép cộng số nguyên:\\\\"
        "$A + B = [x + (-%s) + %s] + [(-x) + %s + %s]$\\\\"
        "$= [x + (-x)] + [(-%s) + %s + %s + %s]$\\\\"
        "$= 0 + (%s) = %s$.\\\\"
        "Vì $x + (-x) = 0$ với mọi số nguyên $x$, nên tổng $A + B = %s$ luôn không đổi và không phụ thuộc vào giá trị của $x$.\n"
        "\\item Thay $x = %s$ vào từng biểu thức:\\\\"
        "$A = (%s) + (-%s) + %s = %s$.\\\\"
        "$B = (%s) + %s - (-%s) = %s + %s + %s = %s$.\\\\"
        "Kiểm tra lại: $A + B = %s + %s = %s$, hoàn toàn khớp với kết quả ở câu a).\n"
        "\\end{enumEX}"
        % (c, d, c, d,
           a, b, c, d,
           a, b, c, d,
           const_val, const_val, const_val,
           x0, x0, a, b, a_x0,
           -x0, c, d, -x0, c, d, b_x0,
           fmt_p(a_x0), fmt_p(b_x0), a_x0 + b_x0)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang4_p4_b2_c3_ds6(self):
    a = random.randint(80, 160)
    b = random.randint(25, 75)
    c = random.randint(30, 85)
    d = random.randint(50, 130)
    x_val = -c - (-d)
    m_val = -a - x_val + (-b)

    k = random.randint(40, 110)
    target = -k
    # -a - x + (-b) = -k => (-a - b) - x = -k => x = (-a - b) - (-k)
    ab_sum = -a - b
    x_find = ab_sum - target

    noidungcauhoi = (
        "Cho biểu thức $M = (-%s) - x + (-%s)$ với $x$ là số nguyên.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính giá trị của $M$ khi $x = (-%s) - (-%s)$.\n"
        "\\item Tìm số nguyên $x$ để $M$ nhận giá trị bằng số đối của $%s$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, k)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Trước hết, ta tính $x = (-%s) - (-%s) = (-%s) + %s = %s$.\\\\"
        "Thay $x = %s$ vào biểu thức $M$, ta được:\\\\"
        "$M = (-%s) - %s + (-%s) = (-%s) + %s + (-%s) = %s$.\n"
        "\\item Số đối của $%s$ là $%s$. Theo đề bài, ta có:\\\\"
        "$(-%s) - x + (-%s) = %s$.\\\\"
        "Sử dụng tính chất giao hoán và kết hợp của phép cộng (với $-x = +(-x)$):\\\\"
        "$[(-%s) + (-%s)] - x = %s \\Rightarrow (%s) - x = %s$.\\\\"
        "Suy ra $x = (%s) - (%s) = (%s) + %s = %s$.\n"
        "\\end{enumEX}"
        % (c, d, c, d, x_val,
           x_val, a, fmt_p(x_val), b, a, fmt_p(-x_val), b, m_val,
           k, target, a, b, target,
           a, b, target, ab_sum, target,
           ab_sum, target, ab_sum, k, x_find)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

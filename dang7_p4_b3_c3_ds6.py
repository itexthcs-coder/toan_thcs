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

def bt_dang7_p4_b3_c3_ds6(self):
    a = random.randint(25, 65)
    b = random.randint(20, 55)
    c = random.randint(8, 28)
    d = random.randint(15, 48)
    e = random.randint(10, 38)
    x1 = random.randint(8, 22)
    y1 = random.randint(6, 20)
    m_x1y1 = a - x1 - (b + y1 - c)
    const_mn = (a - b + c) + (d - e)

    noidungcauhoi = (
        "Cho hai biểu thức $M = %s - x - (%s + y - %s)$ và $N = (%s + x) - (%s - y)$ với $x, y \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc rồi tính giá trị của biểu thức $M$ khi $x = %s$ và $y = %s$.\n"
        "\\item Tính tổng $M + N$ và giải thích vì sao tổng $M + N$ luôn không đổi với mọi số nguyên $x, y$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, e, x1, y1)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc trong $M$: $M = %s - x - %s - y + %s = (%s) - x - y$.\\\\"
        "Thay $x = %s$, $y = %s$ vào ta được: $M = (%s) - %s - %s = %s$.\n"
        "\\item Ta có $N = %s + x - %s + y = (%s) + x + y$.\\\\"
        "Khi đó $M + N = [(%s) - x - y] + [(%s) + x + y]$\\\\"
        "$= (%s + %s) + (-x + x) + (-y + y) = %s + 0 + 0 = %s$.\\\\"
        "Vì cả $x$ và $y$ đều bị triệt tiêu hết nên $M + N = %s$ luôn không đổi."
        "\n\\end{enumEX}"
        % (a, b, c, a - b + c,
           x1, y1, a - b + c, x1, y1, m_x1y1,
           d, e, d - e,
           a - b + c, d - e,
           fmt_p(a - b + c), fmt_p(d - e), const_mn, const_mn, const_mn)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

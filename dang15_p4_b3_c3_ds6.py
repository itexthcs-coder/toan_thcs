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

def bt_dang15_p4_b3_c3_ds6(self):
    a = random.randint(25, 60)
    b = random.randint(45, 95)
    # B = a - b + x; B > 0 => x > b - a => smallest integer x0 = b - a + 1
    c_val = a - b
    x0 = b - a + 1
    five_x = [x0 + i for i in range(5)]
    sum_five = sum(five_x)

    noidungcauhoi = (
        "Cho biểu thức $B = %s - (%s - x)$ với $x \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc bỏ dấu ngoặc để rút gọn biểu thức $B$.\n"
        "\\item Tìm $5$ giá trị nguyên liên tiếp nhỏ nhất của $x$ sao cho $B$ nhận giá trị là số nguyên dương và tính tổng $5$ giá trị $x$ đó.\n"
        "\\end{enumEX}"
        % (a, b)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc có dấu $-$ đứng trước:\\\\"
        "$B = %s - %s + x = %s + x$.\n"
        "\\item Để $B > 0$ thì $%s + x > 0$, tức là số nguyên $B$ nhỏ nhất là $1$.\\\\"
        "Khi $%s + x = 1$ thì $x = 1 - (%s) = %s$.\\\\"
        "Do đó $5$ giá trị nguyên liên tiếp nhỏ nhất của $x$ để $B > 0$ là: $%s$.\\\\"
        "Tổng của $5$ giá trị $x$ này là: $%s = %s$."
        "\n\\end{enumEX}"
        % (a, b, c_val,
           c_val, c_val, c_val, x0,
           "; ".join(str(v) for v in five_x),
           " + ".join(str(v) for v in five_x), sum_five)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

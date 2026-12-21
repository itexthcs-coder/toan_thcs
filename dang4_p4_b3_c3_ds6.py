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

def bt_dang4_p4_b3_c3_ds6(self):
    a = random.randint(250, 750)
    b = random.randint(120, 380)
    c = random.randint(180, 420)
    d = random.randint(45, 95)
    k_val = d

    x1 = random.randint(15, 55)
    x2 = random.randint(40, 95)
    x3 = random.randint(18, 65)
    l_val = x1 - x3

    noidungcauhoi = (
        "Tính giá trị các biểu thức sau bằng cách bỏ dấu ngoặc hợp lí:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $K = %s + [%s - (%s + %s)] - [%s - (%s + %s)]$.\n"
        "\\item $L = [%s + (-%s)] - [-%s - (-%s)]$.\n"
        "\\end{enumEX}"
        % (a, b, b, a, c, d, c, x1, x2, x2, x3)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc tròn bên trong các dấu ngoặc vuông trước:\\\\"
        "$K = %s + [%s - %s - %s] - [%s - %s - %s]$\\\\"
        "$= %s + (-%s) - (-%s) = %s - %s + %s = %s$.\n"
        "\\item Bỏ dấu ngoặc tròn rồi bỏ dấu ngoặc vuông:\\\\"
        "$L = [%s - %s] - [-%s + %s] = %s - %s + %s - %s$\\\\"
        "$= (%s - %s) + (-%s + %s) = %s + 0 = %s$."
        "\n\\end{enumEX}"
        % (a, b, b, a, c, d, c,
           a, a, d, a, a, d, k_val,
           x1, x2, x2, x3, x1, x2, x2, x3,
           x1, x3, x2, x2, l_val, l_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

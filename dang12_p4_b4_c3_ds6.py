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

def bt_dang12_p4_b4_c3_ds6(self):
    p = random.choice([3, 5])
    a = random.randint(2, 7)
    b = random.randint(1, 5)
    c = p * random.choice([2, 3])
    n0 = -random.randint(6, 15)
    # B = p*(n + a) + (-p)*(b - n) + c = p*(n + a - b + n + c//p) -> always multiple of p
    inner_n0 = n0 + a - b + n0 + (c // p)
    val_n0 = p * inner_n0

    noidungcauhoi = (
        "Cho biểu thức $B = %s \\cdot (n + %s) + (-%s) \\cdot (%s - n) + %s$ với $n \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng tính chất phân phối của phép nhân, hãy viết biểu thức $B$ thành tích của $%s$ với một số nguyên, từ đó chứng tỏ $B$ luôn chia hết cho $%s$ với mọi $n \\in \\mathbb{Z}$.\n"
        "\\item Tính giá trị của $B$ tại $n = %s$ và kiểm tra giá trị tìm được chia hết cho $%s$.\n"
        "\\end{enumEX}"
        % (p, a, p, b, c, p, p, n0, p)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết $(- %s) \\cdot (%s - n) = %s \\cdot [-(%s - n)] = %s \\cdot (n - %s)$ và $%s = %s \\cdot %s$:\\\\"
        "$B = %s \\cdot (n + %s) + %s \\cdot (n - %s) + %s \\cdot %s$\\\\"
        "$= %s \\cdot [(n + %s) + (n - %s) + %s] = %s \\cdot (n + n + %s)$.\\\\"
        "Vì $n \\in \\mathbb{Z}$ nên $n + n + %s$ là một số nguyên. Do $B$ bằng $%s$ nhân với một số nguyên nên $B$ luôn chia hết cho $%s$ với mọi $n \\in \\mathbb{Z}$.\n"
        "\\item Thay $n = %s$ vào biểu thức trên:\\\\"
        "$B = %s \\cdot [(%s) + (%s) + %s] = %s \\cdot (%s) = %s$.\\\\"
        "Vì $%s = %s \\cdot (%s)$ nên $%s$ chia hết cho $%s$."
        "\n\\end{enumEX}"
        % (p, b, p, b, p, b, c, p, c // p,
           p, a, p, b, p, c // p,
           p, a, b, c // p, p, a - b + c // p,
           a - b + c // p, p, p,
           n0,
           p, n0, n0, a - b + c // p, p, inner_n0, val_n0,
           val_n0, p, inner_n0, val_n0, p)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

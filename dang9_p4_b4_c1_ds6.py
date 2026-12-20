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

def bt_dang9_p4_b4_c1_ds6(self):
    s_bc = random.choice([200, 300, 400])
    b = random.randint(45, s_bc - 45)
    while b % 10 == 0:
        b += 1
    c = s_bc - b
    a = s_bc + random.randint(135, 425)
    ans = a - s_bc
    noidungcauhoi = (
        """Xét biểu thức $P = a - b - c$ với $a, b, c \\in \\mathbb{N}$ và $a \\ge b + c$.
\\begin{enumEX}[a)]{1}
\\item Giải thích vì sao $a - b - c = a - (b + c)$ bằng cách đặt $x = a - (b + c)$ và kiểm tra theo định nghĩa phép trừ.
\\item Áp dụng công thức trên để tính nhanh giá trị của biểu thức $M = %s - %s - %s$.
\\end{enumEX}"""
        % (a, b, c)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đặt $x = a - (b + c)$. Theo định nghĩa phép trừ, ta có $x + (b + c) = a$.\\\\
Áp dụng tính chất kết hợp của phép cộng: $(x + b) + c = a$, suy ra $x + b = a - c$ hay $x = (a - c) - b = a - b - c$.\\\\
Vậy $a - b - c = a - (b + c)$ (quy tắc trừ một tổng).
\\item Áp dụng tính nhanh:\\\\
$M = %s - %s - %s = %s - (%s + %s) = %s - %s = %s$.
\\end{enumEX}"""
        % (a, b, c, a, b, c, a, s_bc, ans)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

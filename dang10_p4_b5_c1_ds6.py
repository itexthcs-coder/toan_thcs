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

def bt_dang10_p4_b5_c1_ds6(self):
    q = random.randint(4, 9)
    b = random.randint(15, 38)
    r = random.randint(4, b - 3)
    a = b * q + r
    S = a + b + r

    noidungcauhoi = (
        """Trong một phép chia có dư số tự nhiên $a$ cho $b$ ($b \\neq 0$), biết thương bằng $%s$, số dư bằng $%s$ và tổng của số bị chia, số chia và số dư bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Biểu diễn số bị chia $a$ theo số chia $b$, từ đó tìm số chia $b$.
\\item Tìm số bị chia $a$ và kiểm tra lại điều kiện của số dư.
\\end{enumEX}"""
        % (q, r, S)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Theo định nghĩa phép chia có dư, ta có $a = %s \\cdot b + %s$.\\\\
Thay vào điều kiện $a + b + %s = %s$, ta được:\\\\
$(%s \\cdot b + %s) + b + %s = %s \\Rightarrow %s \\cdot b + %s = %s$.\\\\
Suy ra $%s \\cdot b = %s - %s = %s \\Rightarrow b = %s : %s = %s$.
\\item Số bị chia là: $a = %s \\cdot %s + %s = %s + %s = %s$.\\\\
Kiểm tra điều kiện số dư: $0 < %s < %s$ (thỏa mãn). Vậy $a = %s$ và $b = %s$.
\\end{enumEX}"""
        % (
            q, r, r, S, q, r, r, S, q + 1, 2 * r, S,
            q + 1, S, 2 * r, S - 2 * r, S - 2 * r, q + 1, b,
            q, b, r, q * b, r, a,
            r, b, a, b,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang11_p4_b4_c1_ds6(self):
    b = random.randint(8, 15)
    x_low = random.randint(10, 16)
    x_high = x_low + random.randint(4, 6)
    a = x_low + b
    c = x_high + b + 3
    d = x_high
    # Condition 1: a <= x + b <= c -> x_low <= x <= x_high + 3
    # Condition 2: d - x in N -> x <= d (= x_high)
    sols = list(range(x_low, x_high + 1))
    sols_str = "; ".join(str(v) for v in sols)
    sum_sols = sum(sols)

    noidungcauhoi = (
        """Tìm tất cả các số tự nhiên $x$ thỏa mãn đồng thời hai điều kiện sau: $%s \\le x + %s \\le %s$ và phép trừ $%s - x$ thực hiện được trong tập hợp $\\mathbb{N}$.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $A$ các số tự nhiên $x$ thỏa mãn bài toán bằng cách liệt kê các phần tử.
\\item Tính tổng tất cả các phần tử của tập hợp $A$.
\\end{enumEX}"""
        % (a, b, c, d)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Từ $%s \\le x + %s \\le %s$, trừ cả ba vế đi $%s$ ta được $%s \\le x \\le %s$.\\\\
Mặt khác, để phép trừ $%s - x$ thực hiện được trong $\\mathbb{N}$ thì $x \\le %s$.\\\\
Kết hợp hai điều kiện trên, ta có $%s \\le x \\le %s$.\\\\
Vậy $A = \\{%s\\}$.
\\item Tập hợp $A$ có $%s - %s + 1 = %s$ phần tử liên tiếp.\\\\
Tổng các phần tử của $A$ là: $\\dfrac{(%s + %s) \\cdot %s}{2} = %s$.
\\end{enumEX}"""
        % (
            a, b, c, b, x_low, x_high + 3,
            d, d, x_low, x_high, sols_str,
            x_high, x_low, len(sols), x_low, x_high, len(sols), sum_sols,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

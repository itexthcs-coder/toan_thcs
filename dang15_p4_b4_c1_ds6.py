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

def bt_dang15_p4_b4_c1_ds6(self):
    n = random.randint(12, 30)
    m = random.randint(25, 65)
    x_test = n + random.randint(8, 25)
    noidungcauhoi = (
        """Cho biểu thức $E = (%s + x) - (x - %s)$ với $x \\in \\mathbb{N}$.
\\begin{enumEX}[a)]{1}
\\item Tìm điều kiện của số tự nhiên $x$ để phép trừ $(x - %s)$ trong biểu thức $E$ thực hiện được trong $\\mathbb{N}$, rồi kiểm tra giá trị của $E$ khi $x = %s$.
\\item Giải thích vì sao với mọi $x \\ge %s$, giá trị của $E$ luôn không phụ thuộc vào $x$ và bằng $%s$.
\\end{enumEX}"""
        % (m, n, n, x_test, n, m + n)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Trong tập hợp $\\mathbb{N}$, phép trừ $x - %s$ thực hiện được khi và chỉ khi $x \\ge %s$.\\\\
Khi $x = %s$ (thỏa mãn $%s \\ge %s$), ta có:\\\\
$E = (%s + %s) - (%s - %s) = %s - %s = %s$.
\\item Với mọi $x \\ge %s$, đặt $y = x - %s \\in \\mathbb{N}$, suy ra $x = y + %s$.\\\\
Khi đó $E = (%s + y + %s) - y = (%s + %s) + y - y = %s$.\\\\
Vậy giá trị của biểu thức $E$ luôn bằng $%s$, không phụ thuộc vào $x$.
\\end{enumEX}"""
        % (
            n, n, x_test, x_test, n, m, x_test, x_test, n, m + x_test, x_test - n, m + n,
            n, n, n, m, n, m, n, m + n, m + n,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

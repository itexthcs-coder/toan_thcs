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

def bt_dang8_p4_b5_c1_ds6(self):
    a = random.randint(24, 58)
    b = random.randint(15, 38)
    k = random.randint(4, 9)
    m = random.randint(3, 8)
    d1 = k * b
    d2 = m * a
    P = a * b

    noidungcauhoi = (
        """Cho tích hai số tự nhiên $a \\cdot b$. Nếu tăng thừa số $a$ thêm $%s$ đơn vị và giữ nguyên $b$ thì tích tăng thêm $%s$ đơn vị; nếu giữ nguyên $a$ và tăng thừa số $b$ thêm $%s$ đơn vị thì tích tăng thêm $%s$ đơn vị.
\\begin{enumEX}[a)]{1}
\\item Tìm hai số $a$ và $b$.
\\item Tính tích ban đầu $a \\cdot b$ và tích mới $(a + %s) \\cdot (b + %s)$.
\\end{enumEX}"""
        % (k, d1, m, d2, k, m)
    )

    new_P = (a + k) * (b + m)
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Khi tăng $a$ thêm $%s$ đơn vị và giữ nguyên $b$: $(a + %s) \\cdot b = a \\cdot b + %s \\cdot b$, nên tích tăng thêm $%s \\cdot b = %s \\Rightarrow b = %s : %s = %s$.\\\\
Khi giữ nguyên $a$ và tăng $b$ thêm $%s$ đơn vị: $a \\cdot (b + %s) = a \\cdot b + %s \\cdot a$, nên tích tăng thêm $%s \\cdot a = %s \\Rightarrow a = %s : %s = %s$.
\\item Tích ban đầu là: $a \\cdot b = %s \\cdot %s = %s$.\\\\
Tích mới là: $(%s + %s) \\cdot (%s + %s) = %s \\cdot %s = %s$.
\\end{enumEX}"""
        % (
            k, k, k, k, d1, d1, k, b,
            m, m, m, m, d2, d2, m, a,
            a, b, fmt_int_space(P), a, k, b, m, a + k, b + m, fmt_int_space(new_P),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

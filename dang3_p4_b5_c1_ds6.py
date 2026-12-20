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

def bt_dang3_p4_b5_c1_ds6(self):
    a = random.randint(18, 45)
    b = random.randint(35, 78)
    c = random.randint(45, 85)
    d = b + c - 100
    while d <= 4:
        b += 10
        d = b + c - 100
    ans_a = a * 100

    p = random.randint(12, 28)
    q = random.randint(15, 42)
    r = 100 - q - 1
    ans_b = p * 100

    noidungcauhoi = (
        """Tính giá trị các biểu thức sau bằng cách hợp lí:
\\begin{enumEX}[a)]{1}
\\item $M = %s \\cdot %s + %s \\cdot %s - %s \\cdot %s$;
\\item $N = %s \\cdot %s + %s \\cdot %s + %s$.
\\end{enumEX}"""
        % (a, b, a, c, a, d, p, q, p, r, p)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đặt thừa số chung $%s$:\\\\
$M = %s \\cdot (%s + %s - %s) = %s \\cdot (%s - %s) = %s \\cdot 100 = %s$.
\\item Viết $%s = %s \\cdot 1$ rồi đặt thừa số chung $%s$:\\\\
$N = %s \\cdot %s + %s \\cdot %s + %s \\cdot 1 = %s \\cdot (%s + %s + 1) = %s \\cdot 100 = %s$.
\\end{enumEX}"""
        % (
            a, a, b, c, d, a, b + c, d, a, fmt_int_space(ans_a),
            p, p, p, p, q, p, r, p, p, q, r, p, fmt_int_space(ans_b),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang4_p4_b5_c1_ds6(self):
    a1 = random.randint(5, 12)
    x1 = random.randint(12, 35)
    b1 = random.randint(15, 42)
    c1 = a1 * x1 - b1

    q2 = random.randint(4, 9)
    e2 = random.randint(12, 25)
    x2 = e2 + random.randint(8, 22)
    d2 = q2 * (x2 - e2)

    noidungcauhoi = (
        """Tìm số tự nhiên $x$ biết:
\\begin{enumEX}[a)]{1}
\\item $%s \\cdot x - %s = %s$;
\\item $%s : (x - %s) = %s$.
\\end{enumEX}"""
        % (a1, b1, c1, d2, e2, q2)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Từ $%s \\cdot x - %s = %s$, suy ra $%s \\cdot x = %s + %s = %s$.\\\\
Do đó $x = %s : %s = %s$.
\\item Từ $%s : (x - %s) = %s$ (điều kiện $x > %s$), suy ra $x - %s = %s : %s = %s$.\\\\
Do đó $x = %s + %s = %s$.
\\end{enumEX}"""
        % (
            a1, b1, c1, a1, c1, b1, a1 * x1, a1 * x1, a1, x1,
            d2, e2, q2, e2, e2, d2, q2, x2 - e2, x2 - e2, e2, x2,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

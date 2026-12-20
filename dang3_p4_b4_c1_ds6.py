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

def bt_dang3_p4_b4_c1_ds6(self):
    a1 = random.randint(15, 65)
    x1 = random.randint(120, 380)
    b1 = a1 + x1

    x2 = random.randint(14, 48)
    b2 = random.randint(18, 62)
    a2 = x2 + b2

    x3 = random.randint(35, 85)
    c3 = random.randint(12, x3 - 8)
    d3 = random.randint(15, 42)
    r3 = (x3 - c3) + d3

    noidungcauhoi = (
        """Tìm số tự nhiên $x$ thỏa mãn:
\\begin{enumEX}[a)]{1}
\\item $%s + x = %s$;
\\item $%s - x = %s$;
\\item $(x - %s) + %s = %s$.
\\end{enumEX}"""
        % (a1, b1, a2, b2, c3, d3, r3)
    )

    step3 = r3 - d3
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Từ $%s + x = %s$, suy ra $x = %s - %s = %s$.
\\item Từ $%s - x = %s$, suy ra $x = %s - %s = %s$.
\\item Từ $(x - %s) + %s = %s$, suy ra $x - %s = %s - %s = %s$.\\\\
Do đó $x = %s + %s = %s$.
\\end{enumEX}"""
        % (
            a1, b1, b1, a1, x1,
            a2, b2, a2, b2, x2,
            c3, d3, r3, c3, r3, d3, step3, step3, c3, x3,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

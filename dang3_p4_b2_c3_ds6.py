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

def bt_dang3_p4_b2_c3_ds6(self):
    a1 = random.randint(12, 45)
    b1 = random.randint(25, 70)
    c1 = random.randint(10, 40)
    rhs1 = -b1 + c1
    x1 = rhs1 + (-a1)

    d2 = random.randint(30, 80)
    e2 = random.randint(10, 35)
    f2 = random.randint(15, 50)
    g2 = random.randint(5, 28)
    rhs2 = -f2 - (-g2)
    u2 = d2 - rhs2
    x2 = u2 - e2
    tot = x1 + x2

    noidungcauhoi = (
        "Tìm số nguyên $x$, biết:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $x - (-%s) = (-%s) + %s$;\n"
        "\\item $%s - (x + %s) = (-%s) - (-%s)$.\n"
        "\\end{enumEX}"
        % (a1, b1, c1, d2, e2, f2, g2)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có $x - (-%s) = x + %s$, và vế phải là $(-%s) + %s = %s$.\\\\"
        "Do đó $x + %s = %s \\Rightarrow x = %s - %s = %s + (-%s) = %s$.\n"
        "\\item Ta có vế phải là $(-%s) - (-%s) = (-%s) + %s = %s$.\\\\"
        "Khi đó $%s - (x + %s) = %s$.\\\\"
        "Suy ra $x + %s = %s - %s = %s + %s = %s$.\\\\"
        "Do đó $x = %s - %s = %s$.\\\\"
        "Vậy $x = %s$ ở câu a) và $x = %s$ ở câu b) (tổng hai giá trị tìm được là $%s + %s = %s$).\n"
        "\\end{enumEX}"
        % (a1, a1, b1, c1, rhs1,
           a1, rhs1, fmt_p(rhs1), a1, fmt_p(rhs1), a1, x1,
           f2, g2, f2, g2, rhs2,
           d2, e2, rhs2,
           e2, d2, fmt_p(rhs2), d2, fmt_p(-rhs2), u2,
           u2, e2, x2,
           x1, x2, fmt_p(x1), fmt_p(x2), tot)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

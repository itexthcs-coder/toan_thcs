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

def bt_dang12_p4_b5_c3_ds6(self):
    a = random.choice([4, 5, 6])
    b = random.choice([-4, -3, -2])
    a_val = 5 * a * b - 3 * (a + b)
    x1 = 15
    x2 = -37
    p1 = (-35) * x1 - (-15) * 37
    p2 = (-35) * x2 - (-15) * 37

    noidungcauhoi = (
        "Tính giá trị của các biểu thức sau:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $A = 5ab - 3(a + b)$ với $a = %s$ và $b = %s$.\n"
        "\\item $P = (-35) \\cdot x - (-15) \\cdot 37$ trong cả hai trường hợp: $x = 15$ và $x = -37$ (tính một cách hợp lí).\n"
        "\\end{enumEX}"
        % (a, b)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Thay $a = %s$ và $b = %s$ vào biểu thức $A$:\\\\"
        "$A = 5 \\cdot %s \\cdot (%s) - 3 \\cdot (%s + (%s)) = (%s) - 3 \\cdot %s = (%s) - %s = %s$.\n"
        "\\item Tính hợp lí $P$ trong từng trường hợp:\\\\"
        "- Với $x = 15$: $P = (-35) \\cdot 15 + 15 \\cdot 37 = 15 \\cdot (-35 + 37) = 15 \\cdot 2 = %s$.\\\\"
        "- Với $x = -37$: $P = (-35) \\cdot (-37) + 15 \\cdot 37 = 35 \\cdot 37 + 15 \\cdot 37 = 37 \\cdot (35 + 15) = 37 \\cdot 50 = %s$."
        "\n\\end{enumEX}"
        % (a, b, a, b, a, b, 5 * a * b, a + b, 5 * a * b, 3 * (a + b), a_val, p1, p2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang2_p4_b4_c1_ds6(self):
    s_a = random.choice([200, 300])
    a1 = random.randint(52, s_a - 52)
    while a1 % 10 == 0:
        a1 += 1
    a3 = s_a - a1
    a2 = random.randint(35, 95)
    while a2 % 10 == 0:
        a2 += 1
    ans_a = s_a + a2

    s_b1 = random.choice([400, 500])
    s_b2 = random.choice([700, 800])
    b1 = random.randint(115, s_b1 - 115)
    while b1 % 10 == 0:
        b1 += 1
    b3 = s_b1 - b1
    b2 = random.randint(123, s_b2 - 123)
    while b2 % 10 == 0 or b2 in (b1, b3):
        b2 += 1
    b4 = s_b2 - b2
    ans_b = s_b1 + s_b2

    noidungcauhoi = (
        """Tính một cách hợp lí (trình bày rõ các bước áp dụng tính chất của phép cộng):
\\begin{enumEX}[a)]{1}
\\item $A = %s + %s + %s$;
\\item $B = %s + %s + %s + %s$.
\\end{enumEX}"""
        % (a1, a2, a3, b1, b2, b3, b4)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có:\\\\
$A = %s + %s + %s = %s + %s + %s$ (tính chất giao hoán)\\\\
$= (%s + %s) + %s$ (tính chất kết hợp)\\\\
$= %s + %s = %s$.
\\item Ta có:\\\\
$B = %s + %s + %s + %s = %s + %s + %s + %s$ (tính chất giao hoán)\\\\
$= (%s + %s) + (%s + %s)$ (tính chất kết hợp)\\\\
$= %s + %s = %s$.
\\end{enumEX}"""
        % (
            a1, a2, a3, a1, a3, a2, a1, a3, a2, s_a, a2, ans_a,
            b1, b2, b3, b4, b1, b3, b2, b4, b1, b3, b2, b4, s_b1, s_b2, fmt_int_space(ans_b),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

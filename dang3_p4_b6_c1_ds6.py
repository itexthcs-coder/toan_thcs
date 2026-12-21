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

def bt_dang3_p4_b6_c1_ds6(self):
    a = random.choice([2, 3, 5])
    k = 3 if a != 5 else 2
    m = random.randint(5, 8)
    n = m - k
    c = random.randint(25, 95)
    b_exp = random.randint(40, 120)
    ans_a = (a ** k) + 1
    ans_b = (2 ** 3) * (3 ** 2) - 1

    noidungcauhoi = (
        """Tính giá trị của các biểu thức sau:
\\begin{enumEX}[a)]{1}
\\item $A = %s^{%s} : %s^{%s} + %s^{%s} : %s^{%s}$;
\\item $B = 2^6 : 2^3 \\cdot 3^5 : 3^3 - %s^0$.
\\end{enumEX}"""
        % (a, m, a, n, c, b_exp, c, b_exp, c)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có $%s^{%s} : %s^{%s} = %s^{%s - %s} = %s^{%s} = %s$;\\\\
$%s^{%s} : %s^{%s} = %s^0 = 1$.\\\\
Vậy $A = %s + 1 = %s$.
\\item Thực hiện rút gọn các lũy thừa cùng cơ số:\\\\
$B = (2^6 : 2^3) \\cdot (3^5 : 3^3) - 1 = 2^3 \\cdot 3^2 - 1 = 8 \\cdot 9 - 1 = 72 - 1 = 71$.
\\end{enumEX}"""
        % (
            a, m, a, n, a, m, n, a, k, a ** k,
            c, b_exp, c, b_exp, c,
            a ** k, ans_a,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

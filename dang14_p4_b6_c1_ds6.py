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

def bt_dang14_p4_b6_c1_ds6(self):
    m = random.randint(2, 4)
    n = random.randint(2, 3)
    dm = random.randint(1, 3)
    dn = random.randint(1, 2)
    p = 2 * m - dm
    q = 2 * n - dn
    val = (2 ** dm) * (3 ** dn)
    extra = random.randint(15, 45)
    noidungcauhoi = (
        """Tính giá trị của các biểu thức sau bằng cách đưa về các lũy thừa có cơ số nguyên tố nhỏ ($2$ và $3$):
\\begin{enumEX}[a)]{1}
\\item $P = (4^{%s} \\cdot 9^{%s}) : (2^{%s} \\cdot 3^{%s})$;
\\item $Q = P + %s^0 \\cdot 5^2$.
\\end{enumEX}"""
        % (m, n, p, q, extra)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đưa $4 = 2^2$ và $9 = 3^2$, ta có $4^{%s} = 2^{%s}$ và $9^{%s} = 3^{%s}$.\\\\
Do đó $P = (2^{%s} \\cdot 3^{%s}) : (2^{%s} \\cdot 3^{%s}) = (2^{%s} : 2^{%s}) \\cdot (3^{%s} : 3^{%s}) = 2^{%s} \\cdot 3^{%s} = %s \\cdot %s = %s$.
\\item Thay $P = %s$ và $%s^0 = 1$, ta được:\\\\
$Q = %s + 1 \\cdot 25 = %s + 25 = %s$.
\\end{enumEX}"""
        % (
            m, 2 * m, n, 2 * n, 2 * m, 2 * n, p, q, 2 * m, p, 2 * n, q, dm, dn, 2 ** dm, 3 ** dn, val,
            val, extra, val, val, val + 25,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

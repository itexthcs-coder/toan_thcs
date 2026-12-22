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

def bt_dang8_p4_b6_c1_ds6(self):
    base = random.choice([2, 3, 4, 5, 6, 7])
    k0 = random.choice([1, 2, 3])
    exps = [k0, k0 + 1, k0 + 2, k0 + 3, k0 + 4, k0 + 5]

    def fmt_pow(b, e):
        return str(b) if e == 1 else "%s^{%s}" % (b, e)

    t = [fmt_pow(base, e) for e in exps]
    c_str = " + ".join(t)
    d1 = 1 + base
    d2 = 1 + base + base ** 2

    noidungcauhoi = (
        """Cho tổng $C = %s$. Bằng cách nhóm các số hạng và đặt thừa số chung, hãy chứng minh:
\\begin{enumEX}[a)]{1}
\\item Tổng $C$ chia hết cho $%s$;
\\item Tổng $C$ chia hết cho $%s$.
\\end{enumEX}"""
        % (c_str, d1, d2)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Nhóm hai số hạng liên tiếp thành từng cặp:\\\\
$C = (%s + %s) + (%s + %s) + (%s + %s) = %s(1 + %s) + %s(1 + %s) + %s(1 + %s)$\\\\
$= %s \\cdot %s + %s \\cdot %s + %s \\cdot %s = %s \\cdot (%s + %s + %s) \\vdots %s$.
\\item Nhóm ba số hạng liên tiếp thành từng nhóm:\\\\
$C = (%s + %s + %s) + (%s + %s + %s) = %s(1 + %s + %s^2) + %s(1 + %s + %s^2)$\\\\
$= %s \\cdot %s + %s \\cdot %s = %s \\cdot (%s + %s) \\vdots %s$.
\\end{enumEX}"""
        % (
            t[0], t[1], t[2], t[3], t[4], t[5],
            t[0], base, t[2], base, t[4], base,
            t[0], d1, t[2], d1, t[4], d1,
            d1, t[0], t[2], t[4], d1,
            t[0], t[1], t[2], t[3], t[4], t[5],
            t[0], base, base, t[3], base, base,
            t[0], d2, t[3], d2,
            d2, t[0], t[3], d2,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

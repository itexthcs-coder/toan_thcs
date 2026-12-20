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

def bt_dang14_p4_b4_c1_ds6(self):
    b = random.randint(15, 35)
    K = random.randint(6, 18)
    if K % 2 == 1:
        K += 1
    a = b + K
    c = random.randint(18, 42)
    ab = a + b
    S = ab + c
    D = ab - c

    noidungcauhoi = (
        """Tìm ba số tự nhiên $a, b, c$ ($a > b$) thỏa mãn đồng thời các điều kiện:\\\\
$a + b + c = %s$; \\quad $a + b - c = %s$; \\quad $a - b = %s$.
\\begin{enumEX}[a)]{1}
\\item Tìm tổng $a + b$ và tìm số $c$.
\\item Tìm hai số $a$ và $b$.
\\end{enumEX}"""
        % (S, D, K)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Coi $(a + b)$ là một số lớn và $c$ là số bé, ta có $(a + b) + c = %s$ và $(a + b) - c = %s$.\\\\
Do đó $a + b = (%s + %s) : 2 = %s$.\\\\
Số $c$ bằng: $%s - %s = %s$.
\\item Với $a + b = %s$ và $a - b = %s$, ta tìm được:\\\\
$a = (%s + %s) : 2 = %s$;\\\\
$b = %s - %s = %s$.\\\\
Vậy $a = %s; b = %s; c = %s$.
\\end{enumEX}"""
        % (S, D, S, D, ab, S, ab, c, ab, K, ab, K, a, ab, a, b, a, b, c)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang10_p4_b6_c1_ds6(self):
    a = random.randint(3, 12)
    base = random.choice([3, 4, 5])
    x1 = a + base
    c = base ** 3
    d = random.randint(5, 18)

    noidungcauhoi = (
        """Tìm các số tự nhiên $x$ thỏa mãn:
\\begin{enumEX}[a)]{1}
\\item $(x - %s)^3 = %s$;
\\item $(x - %s)^4 = x - %s$ (với $x \\ge %s$).
\\end{enumEX}"""
        % (a, c, d, d, d)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có $%s = %s^3$, nên $(x - %s)^3 = %s^3 \\Rightarrow x - %s = %s \\Rightarrow x = %s + %s = %s$.
\\item Đặt $y = x - %s$ ($y \\in \\mathbb{N}$), ta có $y^4 = y$.\\\\
Trong $\\mathbb{N}$, chỉ có $y = 0$ hoặc $y = 1$ thỏa mãn $y^4 = y$ (vì với $y \\ge 2$ thì $y^4 > y$).\\\\
- Nếu $x - %s = 0 \\Rightarrow x = %s$.\\\\
- Nếu $x - %s = 1 \\Rightarrow x = %s$.\\\\
Vậy $x \\in \\{%s; %s\\}$.
\\end{enumEX}"""
        % (c, base, a, base, a, base, base, a, x1, d, d, d, d, d + 1, d, d + 1)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

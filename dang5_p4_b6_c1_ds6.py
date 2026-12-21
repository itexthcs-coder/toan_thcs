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

def bt_dang5_p4_b6_c1_ds6(self):
    # a) 2^x * 4 = 2^m (m >= 5) -> x = m - 2
    # b) 3^x + 3^(x+1) = 4 * 3^k -> x = k
    m = random.randint(5, 9)
    x1 = m - 2
    k = random.randint(3, 7)
    noidungcauhoi = (
        """Tìm số tự nhiên $x$ thỏa mãn:
\\begin{enumEX}[a)]{1}
\\item $2^x \\cdot 4 = 2^{%s}$;
\\item $3^x + 3^{x + 1} = 4 \\cdot 3^{%s}$.
\\end{enumEX}"""
        % (m, k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Viết $4 = 2^2$, phương trình trở thành $2^x \\cdot 2^2 = 2^{%s} \\Rightarrow 2^{x + 2} = 2^{%s}$.\\\\
Suy ra $x + 2 = %s \\Rightarrow x = %s - 2 = %s$.
\\item Viết $3^{x + 1} = 3^x \\cdot 3$ rồi đặt $3^x$ làm thừa số chung:\\\\
$3^x \\cdot (1 + 3) = 4 \\cdot 3^{%s} \\Rightarrow 4 \\cdot 3^x = 4 \\cdot 3^{%s} \\Rightarrow 3^x = 3^{%s} \\Rightarrow x = %s$.
\\end{enumEX}"""
        % (m, m, m, m, x1, k, k, k, k)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

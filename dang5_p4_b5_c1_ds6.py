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

def bt_dang5_p4_b5_c1_ds6(self):
    a = random.randint(6, 15)
    b = a + random.randint(5, 14)
    k = random.randint(3, 7)
    m = random.randint(4, 9)
    x_ans = random.randint(14, 38)
    S = (k + m) * x_ans

    noidungcauhoi = (
        """Tìm các số tự nhiên $x$ thỏa mãn:
\\begin{enumEX}[a)]{1}
\\item $(x - %s) \\cdot (%s - x) = 0$ (với $%s \\le x \\le %s$);
\\item $%sx + %sx = %s$.
\\end{enumEX}"""
        % (a, b, a, b, k, m, S)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Một tích bằng $0$ khi và chỉ khi có ít nhất một thừa số bằng $0$:\\\\
- Trường hợp 1: $x - %s = 0 \\Rightarrow x = %s$ (thỏa mãn $%s \\le %s \\le %s$).\\\\
- Trường hợp 2: $%s - x = 0 \\Rightarrow x = %s$ (thỏa mãn $%s \\le %s \\le %s$).\\\\
Vậy $x \\in \\{%s; %s\\}$.
\\item Áp dụng tính chất phân phối của phép nhân đối với phép cộng:\\\\
$(%s + %s) \\cdot x = %s \\Rightarrow %s \\cdot x = %s \\Rightarrow x = %s : %s = %s$.
\\end{enumEX}"""
        % (
            a, a, a, a, b, b, b, a, b, b, a, b,
            k, m, S, k + m, S, S, k + m, x_ans,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

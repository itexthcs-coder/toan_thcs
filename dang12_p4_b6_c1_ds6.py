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

def bt_dang12_p4_b6_c1_ds6(self):
    mode = random.choice(["b2", "b3"])
    if mode == "b2":
        base = 2
        m = random.choice([12, 16])
        n = random.choice([128, 150])
        sols = [x for x in range(1, 10) if m <= 2 ** x <= n]
    else:
        base = 3
        m = random.choice([9, 20])
        n = random.choice([243, 300])
        sols = [x for x in range(1, 8) if m <= 3 ** x <= n]

    sols_str = "; ".join(str(v) for v in sols)
    pows = [base ** v for v in sols]
    pows_str = " + ".join(str(v) for v in pows)
    tong_pows = sum(pows)

    noidungcauhoi = (
        """Xét tập hợp $A$ gồm tất cả các số tự nhiên $x$ thỏa mãn bất đẳng thức kép $%s \\le %s^x \\le %s$.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $A$ bằng cách liệt kê các phần tử.
\\item Tính tổng các lũy thừa $%s^x$ với $x \\in A$.
\\end{enumEX}"""
        % (m, base, n, base)
    )

    detail = "; ".join(["$%s^{%s} = %s$" % (base, v, base ** v) for v in sols])
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thử các giá trị $x \\in \\mathbb{N}$, ta có: %s (còn $%s^{%s} = %s < %s$ và $%s^{%s} = %s > %s$).\\\\
Vậy $A = \\{%s\\}$.
\\item Tổng các lũy thừa tương ứng là:\\\\
$%s = %s$.
\\end{enumEX}"""
        % (
            detail, base, sols[0] - 1, base ** (sols[0] - 1), m,
            base, sols[-1] + 1, base ** (sols[-1] + 1), n,
            sols_str, pows_str, tong_pows,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

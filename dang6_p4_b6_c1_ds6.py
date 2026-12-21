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

def bt_dang6_p4_b6_c1_ds6(self):
    k = random.choice([5, 6, 8, 10])
    # a) Compare 8^(2k) and 4^(3k) -> equal! Wait let's make 4^m and 8^n not equal, e.g., 4^(3k+1) vs 8^(2k)
    # Better: a) 4^5 vs 8^3 (2^10 vs 2^9), b) 2^(3k) vs 3^(2k) -> 8^k vs 9^k!
    p1 = random.randint(4, 6)
    p2 = p1 - 1
    noidungcauhoi = (
        """Không tính giá trị trực tiếp của mỗi lũy thừa, hãy so sánh hai lũy thừa trong mỗi cặp sau:
\\begin{enumEX}[a)]{1}
\\item $4^{%s}$ và $8^{%s}$;
\\item $2^{%s}$ và $3^{%s}$.
\\end{enumEX}"""
        % (p1, p2, 3 * k, 2 * k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đưa hai lũy thừa về cùng cơ số $2$:\\\\
$4^{%s} = (2^2)^{%s} = 2^{%s}$ và $8^{%s} = (2^3)^{%s} = 2^{%s}$.\\\\
Vì $%s > %s$ nên $2^{%s} > 2^{%s}$, suy ra $4^{%s} > 8^{%s}$.
\\item Đưa hai lũy thừa về cùng số mũ $%s$:\\\\
$2^{%s} = (2^3)^{%s} = 8^{%s}$ và $3^{%s} = (3^2)^{%s} = 9^{%s}$.\\\\
Vì $8 < 9$ nên $8^{%s} < 9^{%s}$, suy ra $2^{%s} < 3^{%s}$.
\\end{enumEX}"""
        % (
            p1, p1, 2 * p1, p2, p2, 3 * p2,
            2 * p1, 3 * p2, 2 * p1, 3 * p2, p1, p2,
            k, 3 * k, k, k, 2 * k, k, k,
            k, k, 3 * k, 2 * k,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang13_p4_b6_c1_ds6(self):
    k1 = random.randint(4, 10)
    k2 = random.randint(5, 11)
    r1 = random.choice([1, 2, 3])
    e2 = 4 * k1 + r1
    e5 = random.randint(15, 40)
    last2 = (2 ** r1) % 10
    sum_last = (last2 + 5) % 10

    noidungcauhoi = (
        """Cho biểu thức $M = 2^{%s} + 5^{%s}$ (biết $2^4 = 16$ và lũy thừa của $16$ luôn tận cùng bằng $6$).
\\begin{enumEX}[a)]{1}
\\item Tìm chữ số tận cùng của $2^{%s}$ và của $5^{%s}$.
\\item Tìm chữ số tận cùng của tổng $M$ và cho biết $M$ có chia hết cho $2$ hay cho $5$ không?
\\end{enumEX}"""
        % (e2, e5, e2, e5)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Viết $%s = 4 \\cdot %s + %s$, nên $2^{%s} = (2^4)^{%s} \\cdot 2^{%s} = 16^{%s} \\cdot %s$.\\\\
Vì $16^{%s}$ có chữ số tận cùng là $6$ nên $16^{%s} \\cdot %s$ có chữ số tận cùng là chữ số tận cùng của $6 \\cdot %s = %s$, tức là $%s$.\\\\
Còn $5^{%s}$ luôn có chữ số tận cùng là $5$.
\\item Tổng $M = 2^{%s} + 5^{%s}$ có chữ số tận cùng bằng chữ số tận cùng của $%s + 5 = %s$, tức là $%s$.\\\\
Vì chữ số tận cùng của $M$ là $%s$ (là số lẻ và khác $0; 5$) nên $M$ không chia hết cho $2$ và cũng không chia hết cho $5$.
\\end{enumEX}"""
        % (
            e2, k1, r1, e2, k1, r1, k1, 2 ** r1,
            k1, k1, 2 ** r1, 2 ** r1, 6 * (2 ** r1), last2, e5,
            e2, e5, last2, last2 + 5, sum_last, sum_last,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

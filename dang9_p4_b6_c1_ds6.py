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

def bt_dang9_p4_b6_c1_ds6(self):
    n = random.randint(10, 16)
    m = random.randint(5, n - 3)
    last_n = 2 * n - 1
    last_m = 2 * m - 1
    sum_n = n ** 2
    sum_m = m ** 2
    diff = sum_n - sum_m

    noidungcauhoi = (
        """Biết rằng tổng của $k$ số lẻ liên tiếp kể từ $1$ luôn bằng $k^2$ (chẳng hạn $1 + 3 + 5 = 3^2$).
\\begin{enumEX}[a)]{1}
\\item Viết hai tổng $A = 1 + 3 + 5 + \\dots + %s$ và $B = 1 + 3 + 5 + \\dots + %s$ dưới dạng bình phương của một số tự nhiên rồi tính giá trị của $A$ và $B$.
\\item Tính tổng các số lẻ từ $%s$ đến $%s$ thông qua hiệu $A - B$.
\\end{enumEX}"""
        % (last_n, last_m, last_m + 2, last_n)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng $A$ gồm $(%s - 1) : 2 + 1 = %s$ số lẻ đầu tiên, nên $A = %s^2 = %s$.\\\\
Tổng $B$ gồm $(%s - 1) : 2 + 1 = %s$ số lẻ đầu tiên, nên $B = %s^2 = %s$.
\\item Tổng các số lẻ từ $%s$ đến $%s$ chính là:\\\\
$(1 + 3 + \\dots + %s) - (1 + 3 + \\dots + %s) = A - B = %s - %s = %s$.
\\end{enumEX}"""
        % (last_n, n, n, sum_n, last_m, m, m, sum_m, last_m + 2, last_n, last_n, last_m, sum_n, sum_m, diff)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

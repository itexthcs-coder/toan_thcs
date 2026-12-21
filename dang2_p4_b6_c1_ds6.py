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

def bt_dang2_p4_b6_c1_ds6(self):
    m = random.randint(2, 5)
    n = random.randint(3, 6)
    base, big, exp_big = random.choice([(5, 25, 2), (2, 8, 3), (3, 9, 2), (3, 27, 3)])
    p = random.randint(5, 8)
    q = random.randint(2, 4)
    noidungcauhoi = (
        """Viết kết quả của mỗi phép tính sau dưới dạng một lũy thừa:
\\begin{enumEX}[a)]{1}
\\item $%s^{%s} \\cdot %s^{%s} \\cdot %s$;
\\item $%s^{%s} \\cdot %s^{%s} : %s^{%s}$.
\\end{enumEX}"""
        % (base, m, base, n, big, base, p, base, q, base, 2)
    )

    total_a = m + n + exp_big
    total_b = p + q - 2
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đưa $%s = %s^{%s}$, ta có:\\\\
$%s^{%s} \\cdot %s^{%s} \\cdot %s = %s^{%s} \\cdot %s^{%s} \\cdot %s^{%s} = %s^{%s + %s + %s} = %s^{%s}$.
\\item Thực hiện nhân chia các lũy thừa cùng cơ số từ trái sang phải:\\\\
$%s^{%s} \\cdot %s^{%s} : %s^2 = %s^{%s + %s} : %s^2 = %s^{%s} : %s^2 = %s^{%s - 2} = %s^{%s}$.
\\end{enumEX}"""
        % (
            big, base, exp_big,
            base, m, base, n, big, base, m, base, n, base, exp_big, base, m, n, exp_big, base, total_a,
            base, p, base, q, base, base, p, q, base, base, p + q, base, base, p + q, base, total_b,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

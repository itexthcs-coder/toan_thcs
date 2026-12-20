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

def bt_dang15_p4_b5_c1_ds6(self):
    b = random.randint(11, 19)
    r1 = random.randint(4, b - 3)
    r2 = random.randint(3, b - 3)
    while r1 + r2 <= b:
        r1 = random.randint(b // 2 + 1, b - 2)
        r2 = random.randint(b // 2 + 1, b - 2)
    q1 = random.randint(5, 12)
    q2 = random.randint(6, 14)
    a = b * q1 + r1
    c = b * q2 + r2
    rem_sum = (a + c) % b
    rem_prod = (a * c) % b

    noidungcauhoi = (
        """Cho hai số tự nhiên $a = %s$ và $c = %s$.
\\begin{enumEX}[a)]{1}
\\item Tìm thương và số dư của mỗi số $a$ và $c$ khi chia cho $%s$.
\\item Không thực hiện phép tính $a + c$ và $a \\cdot c$ trực tiếp rồi chia, hãy viết $a = %s q_1 + r_1$ và $c = %s q_2 + r_2$ để tìm số dư của tổng $(a + c)$ và tích $(a \\cdot c)$ khi chia cho $%s$.
\\end{enumEX}"""
        % (a, c, b, b, b, b)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có $%s = %s \\cdot %s + %s$ (thương $%s$, dư $%s$) và $%s = %s \\cdot %s + %s$ (thương $%s$, dư $%s$).
\\item Với $a = %s \\cdot %s + %s$ và $c = %s \\cdot %s + %s$:\\\\
- Tổng $a + c = %s \\cdot (%s + %s) + (%s + %s) = %s \\cdot %s + %s = %s \\cdot %s + %s$. Vì $0 < %s < %s$ nên $(a + c)$ chia $%s$ dư $%s$.\\\\
- Tích $a \\cdot c = (%s \\cdot %s + %s) \\cdot (%s \\cdot %s + %s) = %s \\cdot (%s \\cdot %s + %s \\cdot %s + %s \\cdot %s) + %s \\cdot %s$.\\\\
Nhận thấy tích đầu chia hết cho $%s$, còn $%s \\cdot %s = %s = %s \\cdot %s + %s$, nên $(a \\cdot c)$ chia $%s$ dư $%s$.
\\end{enumEX}"""
        % (
            a, b, q1, r1, q1, r1, c, b, q2, r2, q2, r2,
            b, q1, r1, b, q2, r2,
            b, q1, q2, r1, r2, b, q1 + q2, r1 + r2, b, q1 + q2 + 1, rem_sum, rem_sum, b, b, rem_sum,
            b, q1, r1, b, q2, r2, b, b * q1, q2, q1, r2, q2, r1, r1, r2,
            b, r1, r2, r1 * r2, b, (r1 * r2) // b, rem_prod, b, rem_prod,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang15_p4_b6_c1_ds6(self):
    k = random.choice([2, 3, 4, 5])
    a, b, c = 3 * k, 4 * k, 5 * k
    noidungcauhoi = (
        """Cho ba số tự nhiên $3; 4; 5$ thỏa mãn đẳng thức $3^2 + 4^2 = 5^2$ ($9 + 16 = 25$).
\\begin{enumEX}[a)]{1}
\\item Kiểm tra xem tổng các bình phương của ba số $%s; %s; %s$ (lần lượt gấp $%s$ lần các số $3; 4; 5$) có thỏa mãn $%s^2 + %s^2 = %s^2$ hay không.
\\item Biểu diễn số $%s^2 + %s^2$ bằng cách đặt $%s^2$ làm thừa số chung từ $(3 \\cdot %s)^2 + (4 \\cdot %s)^2$ để giải thích kết quả câu a).
\\end{enumEX}"""
        % (a, b, c, k, a, b, c, a, b, k, k, k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có $%s^2 + %s^2 = %s + %s = %s$ và $%s^2 = %s$.\\\\
Vậy $%s^2 + %s^2 = %s^2$ (thỏa mãn).
\\item Ta viết $(3 \\cdot %s)^2 = (3 \\cdot %s) \\cdot (3 \\cdot %s) = 3^2 \\cdot %s^2$ và $(4 \\cdot %s)^2 = 4^2 \\cdot %s^2$.\\\\
Khi đó $%s^2 + %s^2 = 3^2 \\cdot %s^2 + 4^2 \\cdot %s^2 = (3^2 + 4^2) \\cdot %s^2 = 5^2 \\cdot %s^2 = (5 \\cdot %s)^2 = %s^2$.
\\end{enumEX}"""
        % (
            a, b, a ** 2, b ** 2, a ** 2 + b ** 2, c, c ** 2, a, b, c,
            k, k, k, k, k, k,
            a, b, k, k, k, k, k, c,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang4_p4_b4_c1_ds6(self):
    a1 = random.randint(1250, 3850)
    b1 = random.randint(4120, 7890)
    a2 = random.randint(115, 285)
    b2 = random.randint(315, 585)
    c2 = random.randint(120, 290)
    noidungcauhoi = (
        """Thay dấu "$?$" bằng số tự nhiên thích hợp trong các đẳng thức sau và nêu rõ tính chất đã sử dụng:
\\begin{enumEX}[a)]{1}
\\item $? + %s = %s + %s$;
\\item $(%s + %s) + ? = %s + (%s + %s)$.
\\end{enumEX}"""
        % (fmt_int_space(a1), fmt_int_space(a1), fmt_int_space(b1), a2, b2, a2, b2, c2)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Theo tính chất giao hoán của phép cộng ($x + y = y + x$), số cần thay vào dấu "$?$" là $%s$.
\\item Theo tính chất kết hợp của phép cộng ($(x + y) + z = x + (y + z)$), số cần thay vào dấu "$?$" là $%s$.
\\end{enumEX}"""
        % (fmt_int_space(b1), str(c2))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

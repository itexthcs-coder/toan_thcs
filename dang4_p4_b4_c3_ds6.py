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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang4_p4_b4_c3_ds6(self):
    a = -random.randint(12, 28)
    b = random.randint(2, 6)
    a_val = (-25) * a * 4 * (-b)

    c = random.randint(7, 19)
    d = -random.randint(2, 5)
    b_val = (-8) * c * (-125) * d

    noidungcauhoi = (
        "Áp dụng tính chất giao hoán và kết hợp của phép nhân số nguyên để tính hợp lí:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $A = (-25) \\cdot (%s) \\cdot 4 \\cdot (-%s)$ và $B = (-8) \\cdot %s \\cdot (-125) \\cdot (%s)$.\n"
        "\\item Tính tổng $A + B$ và tìm số đối của hiệu $A - B$.\n"
        "\\end{enumEX}"
        % (a, b, c, d)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Nhóm các cặp thừa số tạo tích tròn trăm, tròn nghìn:\\\\"
        "$A = [(-25) \\cdot 4] \\cdot [(%s) \\cdot (-%s)] = (-100) \\cdot %s = %s$.\\\\"
        "$B = [(-8) \\cdot (-125)] \\cdot [%s \\cdot (%s)] = 1000 \\cdot (%s) = %s$.\n"
        "\\item Ta có:\\\\"
        "$A + B = %s + (%s) = %s$.\\\\"
        "$A - B = %s - (%s) = %s$, suy ra số đối của hiệu $A - B$ là $%s$."
        "\n\\end{enumEX}"
        % (a, b, (-a) * b, a_val,
           c, d, c * d, b_val,
           a_val, b_val, a_val + b_val,
           a_val, b_val, a_val - b_val, -(a_val - b_val))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang7_p4_b4_c3_ds6(self):
    k = random.choice([3, 4, 5, 6, 7])
    a = random.randint(8, 22)
    b = random.randint(5, 18)
    const_val = k * (a + b)
    x0 = -random.randint(15, 45)
    part1 = k * (x0 + a)
    part2 = (-k) * (x0 - b)

    noidungcauhoi = (
        "Cho biểu thức $A = %s \\cdot (x + %s) + (-%s) \\cdot (x - %s)$ với $x \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng tính chất phân phối của phép nhân, chứng tỏ giá trị của biểu thức $A$ không phụ thuộc vào giá trị của biến $x$.\n"
        "\\item Kiểm tra lại kết quả câu a) bằng cách thay trực tiếp $x = %s$ vào biểu thức ban đầu rồi tính.\n"
        "\\end{enumEX}"
        % (k, a, k, b, x0)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng tính chất phân phối của phép nhân đối với phép cộng và phép trừ:\\\\"
        "$A = %s \\cdot x + %s \\cdot %s + (-%s) \\cdot x - (-%s) \\cdot %s$\\\\"
        "$= [%s \\cdot x + (-%s) \\cdot x] + %s + %s$.\\\\"
        "Vì $%s \\cdot x$ và $(-%s) \\cdot x$ là hai số đối nhau (tổng bằng $0$) nên:\\\\"
        "$A = 0 + %s = %s$.\\\\"
        "Vậy giá trị của $A$ luôn bằng $%s$, không phụ thuộc vào $x$.\n"
        "\\item Thay $x = %s$ vào biểu thức ban đầu:\\\\"
        "$A = %s \\cdot (%s + %s) + (-%s) \\cdot (%s - %s) = %s \\cdot (%s) + (-%s) \\cdot (%s) = (%s) + %s = %s$, trùng khớp với câu a)."
        "\n\\end{enumEX}"
        % (k, k, a, k, k, b,
           k, k, k * a, k * b,
           k, k, const_val, const_val, const_val,
           x0,
           k, x0, a, k, x0, b, k, x0 + a, k, x0 - b, part1, part2, part1 + part2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

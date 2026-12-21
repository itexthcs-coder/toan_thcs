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

def bt_dang15_p4_b4_c3_ds6(self):
    a0 = -random.randint(12, 35)
    b0 = random.randint(15, 40)
    c0 = -random.randint(4, 12)
    e_val = c0 * (b0 - a0)

    noidungcauhoi = (
        "Cho biểu thức $E = a \\cdot (b - c) - b \\cdot (a - c)$ với $a, b, c \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng tính chất phân phối của phép nhân đối với phép trừ để biến đổi và rút gọn $E$ về dạng tích của $c$ với một hiệu.\n"
        "\\item Tính giá trị của $E$ khi $a = %s$, $b = %s$, $c = %s$ và cho biết biểu thức $E = 0$ khi nào?\n"
        "\\end{enumEX}"
        % (a0, b0, c0)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng tính chất phân phối:\\\\"
        "$E = a \\cdot b - a \\cdot c - b \\cdot a + b \\cdot c$.\\\\"
        "Vì $a \\cdot b = b \\cdot a$ nên $a \\cdot b - b \\cdot a = 0$, suy ra:\\\\"
        "$E = b \\cdot c - a \\cdot c = c \\cdot (b - a)$.\n"
        "\\item Thay $a = %s$, $b = %s$, $c = %s$ vào dạng rút gọn:\\\\"
        "$E = (%s) \\cdot [%s - (%s)] = (%s) \\cdot %s = %s$.\\\\"
        "Vì $E = c \\cdot (b - a)$, nên $E = 0$ khi và chỉ khi $c = 0$ hoặc $b - a = 0$ (tức là $a = b$)."
        "\n\\end{enumEX}"
        % (a0, b0, c0, c0, b0, a0, c0, b0 - a0, e_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang10_p4_b2_c3_ds6(self):
    x_val = -random.randint(8, 25)
    y_val = random.randint(5, 22)
    while abs(x_val) == y_val:
        y_val = random.randint(5, 22)
    s_sum = x_val + y_val
    d_diff = x_val - y_val
    two_x = s_sum + d_diff
    opp_diff = -d_diff

    noidungcauhoi = (
        "Tìm hai số nguyên $x$ và $y$ biết tổng của chúng là $x + y = %s$ và hiệu của chúng là $x - y = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Cộng hai đẳng thức đã cho để tìm $x + x$, từ đó xác định số nguyên $x$ và suy ra $y$.\n"
        "\\item Kiểm tra lại hai số vừa tìm được và tính số đối của hiệu $x - y$.\n"
        "\\end{enumEX}"
        % (s_sum, d_diff)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta viết hiệu $x - y = x + (-y)$. Khi cộng $x + y$ với $x + (-y)$, sử dụng tính chất giao hoán và kết hợp của phép cộng số nguyên:\\\\"
        "$(x + y) + (x - y) = [x + y] + [x + (-y)] = (x + x) + [y + (-y)] = (x + x) + 0 = x + x$.\\\\"
        "Mặt khác, theo đề bài: $(x + y) + (x - y) = %s + %s = %s$.\\\\"
        "Suy ra $x + x = %s$. Vì $(%s) + (%s) = %s$ nên $x = %s$.\\\\"
        "Thay $x = %s$ vào $x + y = %s$, ta được $y = %s - (%s) = %s + %s = %s$.\n"
        "\\item Kiểm tra lại:\\\\"
        "$x + y = (%s) + %s = %s$ (đúng);\\\\"
        "$x - y = (%s) - %s = %s$ (đúng).\\\\"
        "Số đối của hiệu $x - y = %s$ là $%s$.\n"
        "\\end{enumEX}"
        % (fmt_p(s_sum), fmt_p(d_diff), two_x,
           two_x, x_val, x_val, two_x, x_val,
           x_val, s_sum, fmt_p(s_sum), x_val, fmt_p(s_sum), -x_val, y_val,
           x_val, fmt_p(y_val), s_sum,
           x_val, fmt_p(y_val), d_diff,
           d_diff, opp_diff)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

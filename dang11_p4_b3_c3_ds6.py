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

def bt_dang11_p4_b3_c3_ds6(self):
    x_sol = random.randint(15, 38)
    y_sol = -random.randint(8, 25)
    a = random.randint(12, 30)
    b = random.randint(10, 28)
    sum_xy = x_sol + y_sol
    diff_xy = x_sol - y_sol
    # Given x - (a - y) = val1  => x + y - a = val1 => x + y = val1 + a
    # Given (x - b) - y = val2 => x - y - b = val2 => x - y = val2 + b
    val1 = sum_xy - a
    val2 = diff_xy - b

    noidungcauhoi = (
        "Cho hai số nguyên $x$ và $y$ thỏa mãn đồng thời hai đẳng thức:\\\\"
        "$x - (%s - y) = %s$ và $(x - %s) - y = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sử dụng quy tắc bỏ dấu ngoặc để tìm giá trị của tổng $x + y$ và hiệu $x - y$.\n"
        "\\item Từ kết quả câu a), hãy tìm hai số nguyên $x$ và $y$.\n"
        "\\end{enumEX}"
        % (a, val1, b, val2)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc ở từng đẳng thức:\\\\"
        "- Từ $x - (%s - y) = %s \\Rightarrow x - %s + y = %s \\Rightarrow x + y = %s + %s = %s$.\\\\"
        "- Từ $(x - %s) - y = %s \\Rightarrow x - %s - y = %s \\Rightarrow x - y = %s + %s = %s$.\n"
        "\\item Cộng hai đẳng thức $x + y = %s$ và $x - y = %s$ theo vế:\\\\"
        "$(x + y) + (x - y) = %s + %s \\Rightarrow x + x = %s$.\\\\"
        "Vì $%s + %s = %s$ nên $x = %s$.\\\\"
        "Thay $x = %s$ vào $x + y = %s$, suy ra $y = %s - %s = %s$."
        "\n\\end{enumEX}"
        % (a, val1, a, val1, fmt_p(val1), a, sum_xy,
           b, val2, b, val2, fmt_p(val2), b, diff_xy,
           sum_xy, diff_xy, fmt_p(sum_xy), fmt_p(diff_xy), 2 * x_sol,
           x_sol, x_sol, 2 * x_sol, x_sol,
           x_sol, sum_xy, fmt_p(sum_xy), x_sol, y_sol)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

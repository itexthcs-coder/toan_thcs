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

def bt_dang1_p4_b3_c3_ds6(self):
    a = random.randint(45, 95)
    b = random.randint(15, 40)
    c = random.randint(25, 65)
    d = random.randint(10, 35)
    in_a = b - c + d
    ans_a = a - in_a

    m = random.randint(25, 70)
    n = random.randint(40, 85)
    p = random.randint(15, 50)
    q = random.randint(20, 60)
    r = random.randint(12, 45)
    ans_b = (-m) + (n - p) - (q - r)

    noidungcauhoi = (
        "Cho hai biểu thức $A = %s - (%s - %s + %s)$ và $B = (-%s) + (%s - %s) - (%s - %s)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy tính giá trị của biểu thức $A$ theo hai cách: Cách $1$ tính trong ngoặc trước; Cách $2$ áp dụng quy tắc bỏ dấu ngoặc trước rồi thực hiện phép tính.\n"
        "\\item Bằng cách bỏ dấu ngoặc rồi nhóm hợp lí, hãy tính giá trị của biểu thức $B$ và tính hiệu $A - B$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, m, n, p, q, r)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính biểu thức $A$ theo hai cách:\\\\"
        "- \\textit{Cách 1 (tính trong ngoặc trước):}\\\\"
        "$A = %s - (%s) = %s$.\\\\"
        "- \\textit{Cách 2 (bỏ dấu ngoặc trước):}\\\\"
        "$A = %s - %s + %s - %s = (%s + %s) - (%s + %s) = %s - %s = %s$.\\\\"
        "Cả hai cách đều cho cùng kết quả $A = %s$.\n"
        "\\item Tính biểu thức $B$:\\\\"
        "$B = -%s + %s - %s - %s + %s = (%s + %s) - (%s + %s + %s) = %s - %s = %s$.\\\\"
        "Hiệu $A - B = %s - %s = %s$."
        "\n\\end{enumEX}"
        % (a, in_a, ans_a,
           a, b, c, d, a, c, b, d, a + c, b + d, ans_a,
           ans_a,
           m, n, p, q, r, n, r, m, p, q, n + r, m + p + q, ans_b,
           fmt_p(ans_a), fmt_p(ans_b), ans_a - ans_b)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

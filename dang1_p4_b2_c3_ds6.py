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

def bt_dang1_p4_b2_c3_ds6(self):
    a = random.randint(15, 65)
    b = random.randint(18, 72)
    while b == a:
        b = random.randint(18, 72)
    c = random.randint(25, 85)
    d = random.randint(12, 60)
    while c == d:
        d = random.randint(12, 60)
    s1 = -a - b
    s2 = -c + d
    diff_cd = abs(c - d)
    if -c + d >= 0:
        step_s2 = "%s - %s = %s" % (d, c, s2)
        cmp_s2 = "dương vì $%s > %s$" % (d, c)
    else:
        step_s2 = "-(%s - %s) = %s" % (c, d, s2)
        cmp_s2 = "âm vì $%s > %s$" % (c, d)

    noidungcauhoi = (
        "Cho hai phép cộng số nguyên: $A = (-%s) + (-%s)$ và $B = (-%s) + %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy chỉ rõ phần dấu và phần số tự nhiên của từng số hạng trong hai biểu thức trên, rồi thực hiện phép tính để tìm $A$ và $B$.\n"
        "\\item Tìm số đối của mỗi kết quả $A, B$ vừa tìm được và kiểm tra tổng của mỗi kết quả với số đối của nó.\n"
        "\\end{enumEX}"
        % (a, b, c, d)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Phân tích phần dấu, phần số tự nhiên và tính tổng:\\\\"
        "- Số $-%s$ có phần dấu là dấu ``$-$'' và phần số tự nhiên là $%s$; số $-%s$ có phần dấu là dấu ``$-$'' và phần số tự nhiên là $%s$.\\\\"
        "Áp dụng quy tắc cộng hai số nguyên âm, ta có:\\\\"
        "$A = (-%s) + (-%s) = -(%s + %s) = %s$.\\\\"
        "- Số $-%s$ có phần dấu là dấu ``$-$'' và phần số tự nhiên là $%s$; số dương $%s$ có phần dấu là dấu ``$+$'' và phần số tự nhiên là $%s$.\\\\"
        "Áp dụng quy tắc cộng hai số nguyên khác dấu (kết quả mang dấu %s), ta có:\\\\"
        "$B = (-%s) + %s = %s$.\n"
        "\\item Số đối của $A = %s$ là $%s$; số đối của $B = %s$ là $%s$.\\\\"
        "Kiểm tra tổng của hai số đối nhau:\\\\"
        "$%s + %s = 0$ và $%s + %s = 0$.\n"
        "\\end{enumEX}"
        % (a, a, b, b, a, b, a, b, s1,
           c, c, d, d, cmp_s2, c, d, step_s2,
           s1, -s1, s2, fmt_p(-s2),
           fmt_p(s1), fmt_p(-s1), fmt_p(s2), fmt_p(-s2))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

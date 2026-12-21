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

def bt_dang15_p4_b2_c3_ds6(self):
    a_sol = -random.randint(8, 25)
    s_total = 3 * a_sol
    n1, n2, n3 = a_sol - 1, a_sol, a_sol + 1
    diff_max_min = n3 - n1  # always 2

    noidungcauhoi = (
        "Xét ba số nguyên liên tiếp $a - 1$; $a$; $a + 1$ với $a \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sử dụng tính chất giao hoán và kết hợp của phép cộng số nguyên để rút gọn tổng $(a - 1) + a + (a + 1)$ thành tổng của ba số bằng nhau, từ đó giải thích vì sao tổng ba số nguyên liên tiếp luôn chia hết cho $3$.\n"
        "\\item Áp dụng kết quả câu a), tìm ba số nguyên liên tiếp có tổng bằng $%s$ và tính hiệu giữa số lớn nhất và số nhỏ nhất trong ba số đó.\n"
        "\\end{enumEX}"
        % s_total
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết $a - 1 = a + (-1)$, áp dụng tính chất giao hoán và kết hợp:\\\\"
        "$(a - 1) + a + (a + 1) = [a + (-1)] + a + (a + 1) = (a + a + a) + [(-1) + 1] = a + a + a$.\\\\"
        "Vì tổng của ba số nguyên liên tiếp luôn bằng tổng của ba số bằng $a$ cộng lại (gấp $3$ lần $a$), nên tổng đó luôn chia hết cho $3$.\n"
        "\\item Gọi ba số nguyên liên tiếp cần tìm là $a - 1$; $a$; $a + 1$.\\\\"
        "Theo câu a), ta có $a + a + a = %s$.\\\\"
        "Mà $(%s) + (%s) + (%s) = %s$, suy ra $a = %s$.\\\\"
        "Vậy ba số nguyên liên tiếp cần tìm là: $%s$; $%s$; $%s$.\\\\"
        "Hiệu giữa số lớn nhất và số nhỏ nhất là: $(%s) - (%s) = (%s) + %s = %s$.\n"
        "\\end{enumEX}"
        % (s_total, a_sol, a_sol, a_sol, s_total, a_sol,
           n1, n2, n3,
           n3, n1, n3, -n1, diff_max_min)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

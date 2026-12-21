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

def bt_dang17_p4_b4_c3_ds6(self):
    c1 = random.randint(15, 28)
    k1 = random.randint(4, 7)
    c2 = random.randint(25, 45)
    k2 = random.randint(2, 4)
    p = random.randint(50, 95)
    k3 = random.randint(3, 5)
    tot_chi = k1 * (-c1) + k2 * (-c2)
    tot_thu = k3 * p
    s0 = random.randint(250, 450)
    s_end = s0 + tot_thu + tot_chi

    noidungcauhoi = (
        "Bạn Cao dùng số nguyên âm để ghi các khoản chi tiêu (đơn vị: nghìn đồng) và số dương để ghi các khoản thu nhập. Ban đầu Cao có $%s$ nghìn đồng. Trong một tuần, Cao có $%s$ lần chi ăn sáng hết $-%s$ nghìn đồng mỗi lần, $%s$ lần chi mua đồ dùng học tập hết $-%s$ nghìn đồng mỗi lần, và $%s$ buổi làm thêm thu về $+%s$ nghìn đồng mỗi buổi.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng phép nhân số nguyên để tính tổng số tiền đã chi và tổng số tiền thu thêm trong tuần.\n"
        "\\item Tính số tiền bạn Cao còn lại vào cuối tuần và cho biết số tiền đó tăng hay giảm bao nhiêu so với đầu tuần.\n"
        "\\end{enumEX}"
        % (s0, k1, c1, k2, c2, k3, p)
    )

    net = tot_thu + tot_chi
    net_desc = "tăng thêm $%s$ nghìn đồng" % net if net > 0 else ("giảm đi $%s$ nghìn đồng" % (-net) if net < 0 else "không thay đổi")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tổng số tiền chi trong tuần là:\\\\"
        "$%s \\cdot (-%s) + %s \\cdot (-%s) = (%s) + (%s) = %s$ (nghìn đồng), tức là đã chi hết $%s$ nghìn đồng.\\\\"
        "Tổng số tiền thu thêm trong tuần là: $%s \\cdot %s = %s$ (nghìn đồng).\n"
        "\\item Số tiền còn lại vào cuối tuần là:\\\\"
        "$%s + %s + (%s) = %s$ (nghìn đồng).\\\\"
        "Mức biến động trong tuần là $%s + (%s) = %s$ (nghìn đồng), nên số tiền cuối tuần %s so với đầu tuần."
        "\n\\end{enumEX}"
        % (k1, c1, k2, c2, -k1 * c1, -k2 * c2, tot_chi, -tot_chi,
           k3, p, tot_thu,
           s0, tot_thu, tot_chi, s_end,
           tot_thu, tot_chi, net, net_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

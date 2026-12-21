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

def bt_dang6_p4_b3_c3_ds6(self):
    k = random.randint(18, 45)
    last_odd = 2 * k - 1
    last_even = 2 * k
    s_val = -k
    a_start = random.randint(10, 30)
    # T = a_start - (a_start + 1) + (a_start + 2) - ... - (a_start + 2*k - 1) -> also -k!
    # Or make T have opposite sign: -a_start + (a_start+1) - ... + (a_start + 2*k - 1) = +k
    t_val = k

    noidungcauhoi = (
        "Cho hai tổng sau:\\\\"
        "$S = 1 - 2 + 3 - 4 + \\dots + %s - %s$;\\\\"
        "$T = -%s + %s - %s + %s - \\dots + %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Đặt dấu ngoặc nhóm từng cặp hai số hạng liên tiếp để tính hợp lí giá trị của $S$.\n"
        "\\item Tính giá trị của $T$ (biết $T$ gồm $%s$ số hạng) và tính hiệu $T - S$.\n"
        "\\end{enumEX}"
        % (last_odd, last_even,
           a_start, a_start + 1, a_start + 2, a_start + 3, a_start + 2 * k - 1,
           2 * k)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Dãy số trong $S$ có $%s$ số hạng, chia thành $%s$ cặp:\\\\"
        "$S = (1 - 2) + (3 - 4) + \\dots + (%s - %s) = (-1) + (-1) + \\dots + (-1) = %s$.\n"
        "\\item Nhóm $T$ thành $%s$ cặp liên tiếp bằng dấu ngoặc:\\\\"
        "$T = (-%s + %s) + (-%s + %s) + \\dots + (-%s + %s)$.\\\\"
        "Mỗi cặp đều bằng $1$, nên $T = %s$.\\\\"
        "Vậy $T - S = %s - (%s) = %s$."
        "\n\\end{enumEX}"
        % (2 * k, k, last_odd, last_even, s_val,
           k, a_start, a_start + 1, a_start + 2, a_start + 3, a_start + 2 * k - 2, a_start + 2 * k - 1,
           t_val,
           t_val, s_val, t_val - s_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

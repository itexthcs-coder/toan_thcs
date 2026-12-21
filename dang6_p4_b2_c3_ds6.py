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

def bt_dang6_p4_b2_c3_ds6(self):
    k = random.randint(25, 60)
    last_pos = 2 * k - 1
    last_neg = -2 * k
    s_val = -k
    next1 = -(2 * k + 1)
    next2 = 2 * k + 2
    t_val = s_val + next1 + next2

    noidungcauhoi = (
        "Cho tổng $S = 1 + (-2) + 3 + (-4) + \\dots + %s + (%s)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Trình bày cách nhóm các số hạng thích hợp để tính giá trị của $S$.\n"
        "\\item Xét tổng mở rộng $T = S + (%s) + %s$. Tính $T$ và cho biết $T$ là số nguyên âm hay số nguyên dương.\n"
        "\\end{enumEX}"
        % (last_pos, last_neg, next1, next2)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Dãy số trong $S$ gồm $%s$ số nguyên (tương ứng từ $1$ đến $%s$), ta chia thành $%s$ cặp liên tiếp:\\\\"
        "$S = [1 + (-2)] + [3 + (-4)] + \\dots + [%s + (%s)]$.\\\\"
        "Mỗi cặp đều có giá trị bằng $-1$ ($1 + (-2) = -1$, $3 + (-4) = -1$, \\dots, $%s + (%s) = -1$).\\\\"
        "Tổng cộng có $%s$ số $-1$ cộng với nhau nên $S = %s$.\n"
        "\\item Ta nhóm hai số hạng cuối của $T$:\\\\"
        "$(%s) + %s = %s - %s = 1$.\\\\"
        "Khi đó $T = S + [(%s) + %s] = (%s) + 1 = %s$.\\\\"
        "Vì $%s < 0$ nên $T$ là số nguyên âm.\n"
        "\\end{enumEX}"
        % (2 * k, 2 * k, k,
           last_pos, last_neg, last_pos, last_neg,
           k, s_val,
           next1, next2, next2, -next1,
           next1, next2, s_val, t_val,
           t_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

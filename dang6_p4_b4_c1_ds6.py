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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang6_p4_b4_c1_ds6(self):
    a1 = random.choice([1, 2, 3, 5])
    d = random.choice([2, 3])
    n_terms = random.choice([9, 10, 11])
    seq = [a1 + i * d for i in range(n_terms)]
    ans = sum(seq)
    k = random.randint(4, 9)
    noidungcauhoi = (
        """Cho tổng $S = %s + %s + %s + \\dots + %s$ (các số hạng liên tiếp hơn kém nhau $%s$ đơn vị).
\\begin{enumEX}[a)]{1}
\\item Tổng $S$ có bao nhiêu số hạng? Tính giá trị của $S$ một cách hợp lí.
\\item Tìm số tự nhiên $x$ thỏa mãn $x - S = %s$.
\\end{enumEX}"""
        % (seq[0], seq[1], seq[2], seq[-1], d, k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Số số hạng của tổng $S$ là: $(%s - %s) : %s + 1 = %s$ (số hạng).\\\\
Giá trị của tổng $S$ là:\\\\
$S = \\dfrac{(%s + %s) \\cdot %s}{2} = \\dfrac{%s \\cdot %s}{2} = %s$.
\\item Thay $S = %s$ vào $x - S = %s$, ta có:\\\\
$x - %s = %s \\Rightarrow x = %s + %s = %s$.
\\end{enumEX}"""
        % (seq[-1], seq[0], d, n_terms, seq[0], seq[-1], n_terms, seq[0] + seq[-1], n_terms, ans, ans, k, ans, k, k, ans, ans + k)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

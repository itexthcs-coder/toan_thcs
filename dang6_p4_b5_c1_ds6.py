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

def bt_dang6_p4_b5_c1_ds6(self):
    k = random.randint(15, 45)
    n_test = random.randint(12, 30)
    val_test = n_test * (n_test + 1) + 2 * k
    noidungcauhoi = (
        """Cho biểu thức $A = n \\cdot (n + 1) + %s$ với $n \\in \\mathbb{N}$.
\\begin{enumEX}[a)]{1}
\\item Giải thích vì sao với mọi số tự nhiên $n$, tích $n \\cdot (n + 1)$ luôn là số chẵn (chia hết cho $2$).
\\item Chứng tỏ rằng giá trị của $A$ luôn chia hết cho $2$ với mọi $n \\in \\mathbb{N}$, và kiểm tra bằng phép tính cụ thể khi $n = %s$.
\\end{enumEX}"""
        % (2 * k, n_test)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Với mọi số tự nhiên $n$, có hai trường hợp xảy ra:\\\\
- Nếu $n$ chẵn thì $n = 2q$ ($q \\in \\mathbb{N}$), suy ra $n(n + 1) = 2q(n + 1) \\vdots 2$.\\\\
- Nếu $n$ lẻ thì $n + 1$ là số chẵn nên $n + 1 = 2m$ ($m \\in \\mathbb{N}^*$), suy ra $n(n + 1) = 2mn \\vdots 2$.\\\\
Vậy tích hai số tự nhiên liên tiếp $n(n + 1)$ luôn chia hết cho $2$.
\\item Vì $n(n + 1) \\vdots 2$ và $%s = 2 \\cdot %s \\vdots 2$ nên tổng $A = n(n + 1) + %s$ luôn chia hết cho $2$.\\\\
Kiểm tra với $n = %s$: $A = %s \\cdot %s + %s = %s + %s = %s = 2 \\cdot %s \\vdots 2$.
\\end{enumEX}"""
        % (
            2 * k, k, 2 * k,
            n_test, n_test, n_test + 1, 2 * k, n_test * (n_test + 1), 2 * k, fmt_int_space(val_test), val_test // 2,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

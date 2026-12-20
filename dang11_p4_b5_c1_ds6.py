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

def bt_dang11_p4_b5_c1_ds6(self):
    # M = 2046, N = 1023 -> 2046 = 2 * 1023! Plus 1.33 question on digit 0!
    k = random.choice([12, 15, 18, 25])
    M = 2046
    N = 1023
    prod = N * k
    qM = M // k
    rM = M % k

    noidungcauhoi = (
        """Xét các số tự nhiên có bốn chữ số: gọi $M$ là số tự nhiên nhỏ nhất có bốn chữ số khác nhau và đều là số chẵn; $N$ là số tự nhiên nhỏ nhất có bốn chữ số khác nhau.
\\begin{enumEX}[a)]{1}
\\item Tìm hai số $M$ và $N$, rồi biểu diễn số $M$ thành tổng giá trị các chữ số của nó.
\\item Tính tích $N \\cdot %s$ và thực hiện phép chia $M : %s$ (nêu rõ thương và số dư).
\\end{enumEX}"""
        % (k, k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item - Chọn bốn chữ số chẵn khác nhau nhỏ nhất là $0; 2; 4; 6$. Vì chữ số hàng nghìn khác $0$ nên $M = 2\\,046$.\\\\
- Chọn bốn chữ số khác nhau nhỏ nhất là $0; 1; 2; 3$. Vì chữ số hàng nghìn khác $0$ nên $N = 1\\,023$.\\\\
Biểu diễn $M$ thành tổng giá trị các chữ số:\\\\
$2\\,046 = 2 \\cdot 1\\,000 + 0 \\cdot 100 + 4 \\cdot 10 + 6 = 2 \\cdot 1\\,000 + 4 \\cdot 10 + 6$.
\\item Tính tích: $N \\cdot %s = 1\\,023 \\cdot %s = %s$.\\\\
Thực hiện phép chia $2\\,046 : %s$, ta có $2\\,046 = %s \\cdot %s + %s$, nên thương là $%s$ và số dư là $%s$.
\\end{enumEX}"""
        % (k, k, fmt_int_space(prod), k, k, qM, rM, qM, rM)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

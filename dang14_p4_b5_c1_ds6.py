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

def bt_dang14_p4_b5_c1_ds6(self):
    b = random.randint(15, 28)
    r = random.randint(4, b - 3)
    q = random.randint(18, 35)
    # Pick M = b*q + r2 where r2 != r, say M = b*q + r - 2 (if r >= 5 -> n = b*q + r? Wait: M < b*q + r so n_min = b*q + r!)
    # Even better: pick M = b*q + (b - 1), then next number with remainder r is b*(q + 1) + r!
    M = b * q + r + 1
    n_ans = b * (q + 1) + r
    n_next = b * (q + 2) + r

    noidungcauhoi = (
        """Xét các số tự nhiên $n$ lớn hơn $%s$ sao cho khi chia $n$ cho $%s$ thì được số dư bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Thực hiện phép chia $%s : %s$, từ đó tìm số tự nhiên $n$ nhỏ nhất thỏa mãn bài toán.
\\item Tìm số tự nhiên $n$ nhỏ thứ hai thỏa mãn điều kiện trên và tính tích của hai số tìm được.
\\end{enumEX}"""
        % (M, b, r, M, b)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có $%s : %s = %s$ (dư $%s$), tức là $%s = %s \\cdot %s + %s$.\\\\
Số tự nhiên chia cho $%s$ dư $%s$ có dạng $n = %s \\cdot k + %s$.\\\\
Với $k = %s$ thì $n = %s < %s$ (loại). Với $k = %s$ thì $n = %s \\cdot %s + %s = %s > %s$ (thỏa mãn).\\\\
Vậy số nhỏ nhất cần tìm là $%s$.
\\item Số nhỏ thứ hai ứng với $k = %s$ là: $%s \\cdot %s + %s = %s$.\\\\
Tích của hai số vừa tìm được là: $%s \\cdot %s = %s$.
\\end{enumEX}"""
        % (
            M, b, q, r + 1, M, b, q, r + 1,
            b, r, b, r,
            q, b * q + r, M, q + 1, b, q + 1, r, n_ans, M, n_ans,
            q + 2, b, q + 2, r, n_next, n_ans, n_next, fmt_int_space(n_ans * n_next),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang7_p4_b6_c1_ds6(self):
    n = random.choice([6, 7, 8, 9])
    ans = (2 ** (n + 1)) - 1
    noidungcauhoi = (
        """Cho tổng $S = 1 + 2 + 2^2 + 2^3 + \\dots + 2^{%s}$.
\\begin{enumEX}[a)]{1}
\\item Bằng cách tính $2S$ rồi xét hiệu $2S - S$, hãy chứng minh $S = 2^{%s} - 1$.
\\item Áp dụng kết quả câu a) để tính giá trị của $S$ và tìm số tự nhiên $x$ thỏa mãn $S + 1 = 2^x$.
\\end{enumEX}"""
        % (n, n + 1)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Nhân cả hai vế của $S$ với $2$:\\\\
$2S = 2 \\cdot (1 + 2 + 2^2 + \\dots + 2^{%s}) = 2 + 2^2 + 2^3 + \\dots + 2^{%s} + 2^{%s}$.\\\\
Lấy $2S$ trừ đi $S$, các số hạng từ $2$ đến $2^{%s}$ triệt tiêu nhau:\\\\
$2S - S = (2 + 2^2 + \\dots + 2^{%s} + 2^{%s}) - (1 + 2 + \\dots + 2^{%s}) = 2^{%s} - 1$.\\\\
Vậy $S = 2^{%s} - 1$.
\\item Thay $2^{%s} = %s$, ta tính được $S = %s - 1 = %s$.\\\\
Từ $S + 1 = 2^x \\Rightarrow (2^{%s} - 1) + 1 = 2^x \\Rightarrow 2^{%s} = 2^x \\Rightarrow x = %s$.
\\end{enumEX}"""
        % (
            n, n, n + 1, n, n, n + 1, n, n + 1, n + 1,
            n + 1, fmt_int_space(2 ** (n + 1)), fmt_int_space(2 ** (n + 1)), fmt_int_space(ans),
            n + 1, n + 1, n + 1,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang13_p4_b5_c1_ds6(self):
    a = random.randint(4, 9)
    b = random.randint(5, 14)
    c = random.randint(3, 10)
    x_test = c + random.randint(4, 12)
    ans = a * (b + c)

    noidungcauhoi = (
        """Cho biểu thức $P = %s \\cdot (x + %s) - %s \\cdot (x - %s)$ với số tự nhiên $x \\ge %s$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn biểu thức $P$ bằng tính chất phân phối để chứng tỏ giá trị của $P$ không phụ thuộc vào $x$ và luôn chia hết cho $%s$.
\\item Tính giá trị của $P$ khi $x = %s$ để kiểm chứng lại kết quả.
\\end{enumEX}"""
        % (a, b, a, c, c, a, x_test)
    )

    v1 = a * (x_test + b)
    v2 = a * (x_test - c)
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Với mọi $x \\ge %s$, đặt $y = x - %s \\in \\mathbb{N}$, suy ra $x = y + %s$.\\\\
Áp dụng tính chất phân phối của phép nhân đối với phép cộng và phép trừ:\\\\
$P = %s \\cdot (y + %s + %s) - %s \\cdot y = %s \\cdot y + %s \\cdot %s - %s \\cdot y = %s \\cdot %s = %s$.\\\\
Vậy giá trị của $P$ luôn bằng $%s$ (không phụ thuộc vào $x$) và luôn chia hết cho $%s$ (với thương là $%s$).
\\item Thay $x = %s$ vào biểu thức ban đầu:\\\\
$P = %s \\cdot (%s + %s) - %s \\cdot (%s - %s) = %s \\cdot %s - %s \\cdot %s = %s - %s = %s$ (khớp với câu a)).
\\end{enumEX}"""
        % (
            c, c, c, a, c, b, a, a, a, b + c, a, a, b + c, ans, ans, a, b + c,
            x_test, a, x_test, b, a, x_test, c, a, x_test + b, a, x_test - c, v1, v2, ans,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

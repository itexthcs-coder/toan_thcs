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

def bt_dang8_p4_b4_c1_ds6(self):
    b = random.randint(25, 65)
    hieu = random.randint(14, 38)
    a = b + hieu
    tong = a + b
    k = random.randint(6, 15)
    noidungcauhoi = (
        """Cho hai số tự nhiên $a$ và $b$ ($a > b$) có tổng bằng $%s$ và hiệu bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Tìm hai số $a$ và $b$.
\\item Nếu tăng $a$ thêm $%s$ đơn vị và giữ nguyên $b$ thì tổng mới và hiệu mới bằng bao nhiêu? Nếu cùng thêm $%s$ vào cả $a$ và $b$ thì hiệu mới thay đổi thế nào?
\\end{enumEX}"""
        % (tong, hieu, k, k)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Số lớn $a$ là: $(%s + %s) : 2 = %s$.\\\\
Số bé $b$ là: $%s - %s = %s$.
\\item Khi tăng $a$ thêm $%s$ đơn vị thành $%s + %s = %s$ và giữ nguyên $b = %s$:\\\\
- Tổng mới là: $%s + %s = %s$ (tăng thêm $%s$ đơn vị).\\\\
- Hiệu mới là: $%s - %s = %s$ (tăng thêm $%s$ đơn vị).\\\\
Nếu cùng thêm $%s$ vào cả $a$ và $b$ thì $(a + %s) - (b + %s) = a - b = %s$, nên hiệu mới không thay đổi và vẫn bằng $%s$.
\\end{enumEX}"""
        % (
            tong, hieu, a, tong, a, b,
            k, a, k, a + k, b,
            a + k, b, tong + k, k,
            a + k, b, hieu + k, k,
            k, k, k, hieu, hieu,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

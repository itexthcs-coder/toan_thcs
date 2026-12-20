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

def bt_dang12_p4_b4_c1_ds6(self):
    a = random.randint(45, 95)
    b = random.randint(25, a - 15)
    tong_cu = a + b
    hieu_cu = a - b
    m = random.randint(12, 24)
    n = random.randint(5, 11)
    tong_moi = tong_cu + m - n
    hieu_moi = hieu_cu + m + n

    noidungcauhoi = (
        """Trong một phép tính giữa hai số tự nhiên $a$ và $b$ ($a > b > %s$), nếu tăng số thứ nhất thêm $%s$ đơn vị và giảm số thứ hai đi $%s$ đơn vị thì được hai số mới có tổng bằng $%s$ và hiệu (số mới thứ nhất trừ số mới thứ hai) bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Tìm tổng và hiệu ban đầu của hai số $a$ và $b$.
\\item Tìm giá trị của hai số $a$ và $b$.
\\end{enumEX}"""
        % (n + 5, m, n, tong_moi, hieu_moi)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng mới là $(a + %s) + (b - %s) = (a + b) + %s = %s$, suy ra tổng ban đầu là:\\\\
$a + b = %s - %s = %s$.\\\\
Hiệu mới là $(a + %s) - (b - %s) = (a - b) + (%s + %s) = (a - b) + %s = %s$, suy ra hiệu ban đầu là:\\\\
$a - b = %s - %s = %s$.
\\item Từ $a + b = %s$ và $a - b = %s$, ta tìm được:\\\\
$a = (%s + %s) : 2 = %s$;\\\\
$b = %s - %s = %s$.
\\end{enumEX}"""
        % (
            m, n, m - n, tong_moi, tong_moi, m - n, tong_cu,
            m, n, m, n, m + n, hieu_moi, hieu_moi, m + n, hieu_cu,
            tong_cu, hieu_cu, tong_cu, hieu_cu, a, tong_cu, a, b,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

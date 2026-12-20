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
def bt_dang2_p4_b3_c1_ds6(self):
    p1 = random.randint(12, 89)
    d1 = random.randint(1, 8)
    d2 = d1 + 1
    tail1 = random.randint(100, 999)
    tail2 = random.randint(100, 999)
    mid = random.randint(10, 89)
    m_gt = random.choice([True, False])
    if m_gt:
        m = p1 * 1000000 + mid * 10000 + d2 * 1000 + tail1
        n = p1 * 1000000 + mid * 10000 + d1 * 1000 + tail2
        sign = ">"
        small_var, big_var = "n", "m"
        small_val, big_val = n, m
        cmp_digits = "%s > %s" % (d2, d1)
    else:
        m = p1 * 1000000 + mid * 10000 + d1 * 1000 + tail1
        n = p1 * 1000000 + mid * 10000 + d2 * 1000 + tail2
        sign = "<"
        small_var, big_var = "m", "n"
        small_val, big_val = m, n
        cmp_digits = "%s < %s" % (d1, d2)
    hieu = big_val - small_val

    noidungcauhoi = (
        """Cho hai số tự nhiên $m = %s$ và $n = %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy so sánh hai số $m$ và $n$ bằng cách xét từng cặp chữ số ở cùng một hàng kể từ trái sang phải, rồi viết kết quả dùng kí hiệu "$<$" hoặc "$>$".
\\item Trên tia số nằm ngang, trong hai điểm $m$ và $n$, điểm nào nằm trước, điểm nào nằm sau? Tính hiệu giữa số lớn hơn và số bé hơn.
\\end{enumEX}"""
        % (fmt_int_space(m), fmt_int_space(n))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Cả hai số $m$ và $n$ đều có $8$ chữ số.\\
Xét từng cặp chữ số ở cùng một hàng kể từ trái sang phải, bốn chữ số đầu tiên từ hàng chục triệu đến hàng chục nghìn của hai số đều giống nhau (cùng là $%s%s$).\\
Đến hàng nghìn, ta thấy $%s$ nên $%s %s %s$, tức là $m %s n$.
\\item Trên tia số nằm ngang, vì $%s < %s$ nên điểm $%s$ nằm trước (bên trái) điểm $%s$, còn điểm $%s$ nằm sau (bên phải) điểm $%s$.\\
Hiệu giữa số lớn hơn và số bé hơn là:\\
$%s - %s = %s$.
\\end{enumEX}"""
        % (
            str(p1), str(mid),
            cmp_digits, fmt_int_space(m), sign, fmt_int_space(n), sign,
            small_var, big_var, small_var, big_var, big_var, small_var,
            fmt_int_space(big_val), fmt_int_space(small_val), fmt_int_space(hieu),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

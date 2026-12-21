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

def bt_dang18_p4_b6_c1_ds6(self):
    n_tron = random.choice([2, 3])
    n_trang = random.choice([3, 4])
    n_den = random.choice([2, 5])
    # Convert to móc kép (1 tròn = 2^4 = 16 móc kép, 1 trắng = 2^3 = 8 móc kép, 1 đen = 2^2 = 4 móc kép)
    tong_mk = n_tron * 16 + n_trang * 8 + n_den * 4

    noidungcauhoi = (
        """Trong âm nhạc, quan hệ trường độ giữa các nốt nhạc được viết bằng lũy thừa của $2$ như sau: $1$ nốt tròn $= 2^1$ nốt trắng $= 2^2$ nốt đen $= 2^3$ nốt móc đơn $= 2^4$ nốt móc kép.
\\begin{enumEX}[a)]{1}
\\item Hãy điền số thích hợp vào chỗ trống bằng cách sử dụng phép chia lũy thừa cùng cơ số: $1$ nốt trắng bằng bao nhiêu nốt móc đơn? $1$ nốt đen bằng bao nhiêu nốt móc kép?
\\item Một bản nhạc gồm $%s$ nốt tròn, $%s$ nốt trắng và $%s$ nốt đen có tổng trường độ bằng bao nhiêu nốt móc kép?
\\end{enumEX}"""
        % (n_tron, n_trang, n_den)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì $1$ tròn $= 2^1$ trắng $= 2^3$ móc đơn nên $1$ trắng $= 2^3 : 2^1 = 2^2 = 4$ (nốt móc đơn).\\\\
Vì $1$ tròn $= 2^2$ đen $= 2^4$ móc kép nên $1$ đen $= 2^4 : 2^2 = 2^2 = 4$ (nốt móc kép).
\\item Quy đổi từng loại ra nốt móc kép ($1$ tròn $= 2^4 = 16$ móc kép; $1$ trắng $= 2^3 = 8$ móc kép; $1$ đen $= 2^2 = 4$ móc kép):\\\\
Tổng trường độ là: $%s \\cdot 16 + %s \\cdot 8 + %s \\cdot 4 = %s + %s + %s = %s$ (nốt móc kép).
\\end{enumEX}"""
        % (n_tron, n_trang, n_den, n_tron * 16, n_trang * 8, n_den * 4, tong_mk)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

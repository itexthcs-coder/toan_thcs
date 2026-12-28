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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang20_p4_b4_c6_ds6(self):
    # Dạng 20 (Ứng dụng): Chi tiêu tài chính gia đình và gửi tiết kiệm qua các tỉ lệ phân số
    while True:
        b = random.choice([3, 4, 5])
        d = random.choice([3, 4, 5])
        e = random.choice([2, 3, 4])
        a = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        k = random.choice([i for i in range(1, e) if math.gcd(i, e) == 1])
        f_spend = Fraction(a, b)
        f_edu_of_spend = Fraction(c, d)
        f_sav_of_rem = Fraction(k, e)
        L = b * d * e * random.choice([1, 2])
        if 12 <= L <= 45 and Fraction(1) - f_spend > 0:
            break

    f_edu = f_spend * f_edu_of_spend
    money_edu = Fraction(L) * f_edu
    f_rem = Fraction(1) - f_spend
    f_sav = f_rem * f_sav_of_rem
    money_sav = Fraction(L) * f_sav
    money_res = Fraction(L) * (f_rem - f_sav)

    noidungcauhoi = ('''Thu nhập hằng tháng của gia đình bác An là $%s$ triệu đồng. Bác An dành $%s$ tổng thu nhập để chi tiêu sinh hoạt gia đình, trong đó $%s$ số tiền chi tiêu sinh hoạt là tiền đóng học bán trú cho con. Phần thu nhập còn lại sau khi chi tiêu sinh hoạt, bác An trích $%s$ để gửi tiết kiệm và phần dư dùng làm quỹ dự phòng.
\\begin{enumEX}[a)]{1}
\\item Tiền đóng học bán trú cho con chiếm bao nhiêu phần tổng thu nhập hằng tháng và bằng bao nhiêu triệu đồng?
\\item Tính số tiền bác An gửi tiết kiệm và số tiền để vào quỹ dự phòng mỗi tháng.
\\end{enumEX}''' % (
        L, fmt_num(f_spend), fmt_num(f_edu_of_spend), fmt_num(f_sav_of_rem)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Phân số chỉ tiền đóng học bán trú so với tổng thu nhập hằng tháng là:\\\\
$%s \\cdot %s = %s$ (tổng thu nhập).\\\\
Số tiền đóng học bán trú hằng tháng là:\\\\
$%s \\cdot %s = %s$ (triệu đồng).
\\item Phần thu nhập còn lại sau khi chi tiêu sinh hoạt chiếm $1 - %s = %s$ tổng thu nhập.\\\\
Phân số chỉ số tiền gửi tiết kiệm so với tổng thu nhập là: $%s \\cdot %s = %s$.\\\\
Số tiền gửi tiết kiệm mỗi tháng là: $%s \\cdot %s = %s$ (triệu đồng).\\\\
Số tiền còn lại sau sinh hoạt là: $%s \\cdot %s = %s$ (triệu đồng), nên số tiền vào quỹ dự phòng là $%s - %s = %s$ (triệu đồng).
\\end{enumEX}''' % (
        fmt_num(f_spend), fmt_num(f_edu_of_spend), fmt_num(f_edu),
        L, fmt_num(f_edu), fmt_num(money_edu),
        fmt_num(f_spend), fmt_num(f_rem),
        fmt_num(f_rem), fmt_num(f_sav_of_rem), fmt_num(f_sav),
        L, fmt_num(f_sav), fmt_num(money_sav),
        L, fmt_num(f_rem), fmt_num(Fraction(L) * f_rem),
        fmt_num(Fraction(L) * f_rem), fmt_num(money_sav), fmt_num(money_res)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

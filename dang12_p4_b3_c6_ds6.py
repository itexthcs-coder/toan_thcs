# -*- coding: utf-8 -*-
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

def bt_dang12_p4_b3_c6_ds6(self):
    # Dạng 12: Chứng minh công thức tách hiệu và tính tổng dãy phân số quy luật khử liên tiếp
    k = random.choice([1, 2, 3])
    n0 = random.randint(2, 5)
    steps = random.randint(5, 8)
    n_last = n0 + steps * k
    res = Fraction(1, n0) - Fraction(1, n_last + k)

    noidungcauhoi = ('''Cho số tự nhiên $n \\neq 0$ và số tự nhiên $k = %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy chứng minh đẳng thức $\\dfrac{%s}{n(n + %s)} = \\dfrac{1}{n} - \\dfrac{1}{n + %s}$.
\\item Vận dụng kết quả câu a), hãy tính nhanh tổng $S = \\dfrac{%s}{%s \\cdot %s} + \\dfrac{%s}{%s \\cdot %s} + \\dots + \\dfrac{%s}{%s \\cdot %s}$ và so sánh $S$ với $\\dfrac{1}{%s}$.
\\end{enumEX}''' % (k, k, k, k, k, n0, n0 + k, k, n0 + k, n0 + 2 * k, k, n_last, n_last + k, n0))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Biến đổi vế phải bằng quy đồng mẫu số chung $n(n + %s)$:\\\\
$\\dfrac{1}{n} - \\dfrac{1}{n + %s} = \\dfrac{n + %s}{n(n + %s)} - \\dfrac{n}{n(n + %s)} = \\dfrac{(n + %s) - n}{n(n + %s)} = \\dfrac{%s}{n(n + %s)}$ (điều phải chứng minh).
\\item Áp dụng công thức vừa chứng minh cho từng số hạng của $S$:\\\\
$S = \\left(\\dfrac{1}{%s} - \\dfrac{1}{%s}\\right) + \\left(\\dfrac{1}{%s} - \\dfrac{1}{%s}\\right) + \\dots + \\left(\\dfrac{1}{%s} - \\dfrac{1}{%s}\\right)$\\\\
Các số hạng đối nhau liên tiếp ở giữa triệt tiêu hết, chỉ còn:\\\\
$S = \\dfrac{1}{%s} - \\dfrac{1}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $\\dfrac{1}{%s} > 0$ nên $S = \\dfrac{1}{%s} - \\dfrac{1}{%s} < \\dfrac{1}{%s}$.
\\end{enumEX}''' % (
        k, k, k, k, k, k, k, k, k,
        n0, n0 + k, n0 + k, n0 + 2 * k, n_last, n_last + k,
        n0, n_last + k, res.numerator, res.denominator,
        n_last + k, n0, n_last + k, n0
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

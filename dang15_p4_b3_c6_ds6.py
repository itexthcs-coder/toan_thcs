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

def bt_dang15_p4_b3_c6_ds6(self):
    # Dạng 15: Tìm số tự nhiên n (hoặc số nguyên n) để tổng hai phân số cùng mẫu chứa n nhận giá trị nguyên
    k1 = random.randint(1, 3)
    k2 = random.randint(1, 3)
    p = random.choice([2, 3, 4, 5])
    q = random.choice([2, 3, 4, 5])
    while p + q not in [6, 8, 9, 10, 12]:
        q = random.choice([2, 3, 4, 5, 7])
    S_const = p + q
    divs = [d for d in range(1, S_const + 1) if S_const % d == 0]
    divs_str = '; '.join([str(d) for d in divs])
    # Voi moi n trong divs, tinh gia tri nguyen tuong ung k1 + k2 + S_const // n
    vals = [(n, k1 + k2 + S_const // n) for n in divs]
    vals_str = '; '.join(['$n = %s \\Rightarrow A = %s$' % (n, v) for n, v in vals])
    max_n, max_v = vals[0]

    noidungcauhoi = ('''Cho tổng $A = \\dfrac{%sn + %s}{n} + \\dfrac{%sn + %s}{n}$ với $n$ là số tự nhiên khác $0$.
\\begin{enumEX}[a)]{1}
\\item Thực hiện phép cộng rồi tách phần nguyên để viết $A$ thành tổng của một số tự nhiên và một phân số có tử số là hằng số.
\\item Tìm tất cả các số tự nhiên $n$ ($n \\neq 0$) để $A$ nhận giá trị là một số nguyên, và chỉ ra giá trị lớn nhất của $A$.
\\end{enumEX}''' % (k1, p, k2, q))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Cộng hai phân số có cùng mẫu $n$:\\\\
$A = \\dfrac{(%sn + %s) + (%sn + %s)}{n} = \\dfrac{%sn + %s}{n} = \\dfrac{%sn}{n} + \\dfrac{%s}{n} = %s + \\dfrac{%s}{n}$.
\\item Vì $%s$ là số nguyên nên $A$ nhận giá trị nguyên khi và chỉ khi $\\dfrac{%s}{n}$ có giá trị nguyên, tức là $n$ phải là ước dương của $%s$ (vì $n \\in \\mathbb{N}^*$).\\\\
Các ước dương của $%s$ là: $n \\in \\{%s\\}$.\\\\
Thay lần lượt từng giá trị $n$ ta thu được:\\\\
%s.\\\\
Vậy giá trị lớn nhất của $A$ là $%s$ (đạt được khi $n = %s$).
\\end{enumEX}''' % (
        k1, p, k2, q, k1 + k2, S_const, k1 + k2, S_const, k1 + k2, S_const,
        k1 + k2, S_const, S_const, S_const, divs_str, vals_str, max_v, max_n
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

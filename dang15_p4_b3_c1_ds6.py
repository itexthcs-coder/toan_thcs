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
def bt_dang15_p4_b3_c1_ds6(self):
    p = random.randint(10, 25)
    q = p + random.randint(12, 25)
    max_diff = q - p
    min_sum = p + (p + 1)

    noidungcauhoi = (
        """Cho hai số tự nhiên $a, b$ thỏa mãn $0 < a < b$.
\\begin{enumEX}[a)]{1}
\\item Sắp xếp bốn số $a - 1$; $a$; $b$; $b + 1$ theo thứ tự từ bé đến lớn và nêu vị trí của điểm $a - 1$ so với $a$, của điểm $b + 1$ so với $b$ trên tia số nằm ngang.
\\item Biết thêm rằng $%s \\le a < b \\le %s$. Hãy tìm giá trị lớn nhất của hiệu $b - a$ và giá trị nhỏ nhất của tổng $a + b$, chỉ ra cặp số $(a; b)$ đạt các giá trị đó.
\\end{enumEX}"""
        % (str(p), str(q))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì $a > 0$ nên $a - 1 \\in \\mathbb{N}$ là số liền trước của $a$, suy ra $a - 1 < a$.\\
Vì $b + 1$ là số liền sau của $b$ nên $b < b + 1$.\\
Kết hợp với giả thiết $a < b$ và áp dụng tính chất bắc cầu, ta sắp xếp được bốn số theo thứ tự từ bé đến lớn là:\\
$a - 1 < a < b < b + 1$.\\
Trên tia số nằm ngang, điểm $a - 1$ nằm ngay bên trái điểm $a$ và điểm $b + 1$ nằm ngay bên phải điểm $b$.
\\item Với điều kiện $%s \\le a < b \\le %s$:\\
- Để hiệu $b - a$ lớn nhất thì $b$ phải lấy giá trị lớn nhất có thể và $a$ phải lấy giá trị nhỏ nhất có thể. Chọn $a = %s$ và $b = %s$ (thỏa mãn $%s < %s$), ta được giá trị lớn nhất của $b - a$ là $%s - %s = %s$.\\
- Để tổng $a + b$ nhỏ nhất thì $a$ và $b$ đều phải lấy giá trị nhỏ nhất có thể sao cho $a < b$. Chọn $a = %s$ và $b = %s$ (thỏa mãn $%s \\le %s < %s \\le %s$), ta được giá trị nhỏ nhất của $a + b$ là $%s + %s = %s$.
\\end{enumEX}"""
        % (
            str(p), str(q),
            str(p), str(q), str(p), str(q), str(q), str(p), str(max_diff),
            str(p), str(p + 1), str(p), str(p), str(p + 1), str(q), str(p), str(p + 1), str(min_sum),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

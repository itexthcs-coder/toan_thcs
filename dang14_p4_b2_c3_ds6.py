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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang14_p4_b2_c3_ds6(self):
    negs = sorted(random.sample(range(-25, -2), 3))
    poss = sorted(random.sample(range(2, 22), 2))
    nums = negs + poss
    shuffled = list(nums)
    random.shuffle(shuffled)
    nums_sorted = sorted(nums)
    min1, min2 = nums_sorted[0], nums_sorted[1]
    max2, max1 = nums_sorted[-2], nums_sorted[-1]
    sum_max = max1 + max2
    sum_min = min1 + min2
    diff_max = max1 - min1

    noidungcauhoi = (
        "Cho tập hợp $A = \\{%s\\}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Chọn hai số nguyên khác nhau thuộc tập hợp $A$ sao cho tổng của chúng đạt giá trị lớn nhất; chọn hai số nguyên khác nhau thuộc $A$ sao cho tổng của chúng đạt giá trị nhỏ nhất. Tính các tổng đó.\n"
        "\\item Chọn hai số $a, b \\in A$ sao cho hiệu $a - b$ đạt giá trị lớn nhất và giải thích cách chọn.\n"
        "\\end{enumEX}"
        % "; ".join(str(v) for v in shuffled)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sắp xếp các phần tử của $A$ theo thứ tự tăng dần: $%s$.\\\\"
        "- Để tổng hai số lớn nhất, ta chọn hai số lớn nhất trong $A$ là $%s$ và $%s$. Tổng lớn nhất là: $%s + %s = %s$.\\\\"
        "- Để tổng hai số nhỏ nhất, ta chọn hai số nhỏ nhất trong $A$ là $%s$ và $%s$. Tổng nhỏ nhất là: $(%s) + (%s) = %s$.\n"
        "\\item Hiệu $a - b = a + (-b)$ đạt giá trị lớn nhất khi số bị trừ $a$ lớn nhất có thể và số trừ $b$ nhỏ nhất có thể (khi đó $-b$ lớn nhất có thể).\\\\"
        "Trong tập hợp $A$, số lớn nhất là $a = %s$ và số nhỏ nhất là $b = %s$.\\\\"
        "Vậy hiệu lớn nhất là: $%s - (%s) = %s + %s = %s$.\n"
        "\\end{enumEX}"
        % (" < ".join(str(v) for v in nums_sorted),
           max2, max1, max2, max1, sum_max,
           min1, min2, min1, min2, sum_min,
           max1, min1, max1, min1, max1, -min1, diff_max)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

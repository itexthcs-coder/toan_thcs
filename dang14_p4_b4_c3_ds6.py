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

def bt_dang14_p4_b4_c3_ds6(self):
    negs = sorted(random.sample(range(-12, -2), 3))
    poss = sorted(random.sample(range(3, 12), 2))
    nums = negs + poss
    shuffled = list(nums)
    random.shuffle(shuffled)
    prods2 = [nums[i] * nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums))]
    p2_max = max(prods2)
    p2_min = min(prods2)
    prods3 = [nums[i] * nums[j] * nums[k] for i in range(len(nums)) for j in range(i + 1, len(nums)) for k in range(j + 1, len(nums))]
    p3_min = min(prods3)

    noidungcauhoi = (
        "Cho tập hợp $A = \\{%s\\}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Chọn hai số khác nhau thuộc tập hợp $A$ sao cho tích của chúng đạt giá trị lớn nhất; chọn hai số khác nhau thuộc $A$ sao cho tích của chúng đạt giá trị nhỏ nhất.\n"
        "\\item Chọn ba số khác nhau thuộc tập hợp $A$ sao cho tích của ba số đó đạt giá trị nhỏ nhất có thể.\n"
        "\\end{enumEX}"
        % "; ".join(str(v) for v in shuffled)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sắp xếp các phần tử của $A$: $%s$.\\\\"
        "Xét tích các cặp hai số cùng dấu (cho kết quả dương): $%s \\cdot %s = %s$ và $(%s) \\cdot (%s) = %s$. Giá trị lớn nhất của tích hai số là $%s$.\\\\"
        "Xét tích hai số trái dấu có phần số tự nhiên lớn nhất: $(%s) \\cdot %s = %s$. Giá trị nhỏ nhất của tích hai số là $%s$.\n"
        "\\item Để tích ba số nhỏ nhất (mang dấu âm và có phần số tự nhiên lớn nhất), ta chọn $3$ số âm (vì tập hợp có $3$ số âm cho tích âm) hoặc $1$ số âm với $2$ số dương.\\\\"
        "So sánh tất cả các tích ba số âm thu được (tích ba số âm $(%s) \\cdot (%s) \\cdot (%s) = %s$, hoặc $(%s) \\cdot %s \\cdot %s = %s$), tích nhỏ nhất có thể là $%s$."
        "\n\\end{enumEX}"
        % ("; ".join(str(v) for v in sorted(nums)),
           poss[0], poss[1], poss[0] * poss[1], negs[0], negs[1], negs[0] * negs[1], p2_max,
           negs[0], poss[1], negs[0] * poss[1], p2_min,
           negs[0], negs[1], negs[2], negs[0] * negs[1] * negs[2],
           negs[0], poss[0], poss[1], negs[0] * poss[0] * poss[1], p3_min)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

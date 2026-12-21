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

def bt_dang13_p4_b3_c3_ds6(self):
    k = random.choice([1, 2, 3, 4])
    a = random.randint(2, 7)
    b = random.randint(4, 9)
    # -a + b + c = 3 * k => c = 3*k + a - b
    c = 3 * k + a - b
    while c <= 0 or len({a, b, c}) < 3:
        k = random.choice([2, 3, 4, 5])
        b = random.randint(3, 8)
        c = 3 * k + a - b
    n0 = -random.randint(8, 22)
    ans_n0 = 3 * (n0 + k)

    noidungcauhoi = (
        "Cho biểu thức $A = (n - %s) + (n + %s) + (n + %s)$ với $n \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc rồi nhóm hợp lí các số hạng chứa $n$ và các hằng số để viết $A$ dưới dạng tổng của ba số bằng nhau, từ đó chứng tỏ $A$ luôn chia hết cho $3$ với mọi số nguyên $n$.\n"
        "\\item Tính giá trị của $A$ khi $n = %s$ và kiểm tra kết quả đó chia hết cho $3$.\n"
        "\\end{enumEX}"
        % (a, b, c, n0)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc bỏ dấu ngoặc và tính chất giao hoán, kết hợp:\\\\"
        "$A = n - %s + n + %s + n + %s = (n + n + n) + (-%s + %s + %s) = (n + n + n) + %s$.\\\\"
        "Vì $%s = %s + %s + %s$, nên:\\\\"
        "$A = (n + %s) + (n + %s) + (n + %s)$.\\\\"
        "Do $A$ viết được thành tổng của ba số nguyên bằng nhau $(n + %s)$ nên $A$ luôn chia hết cho $3$ với mọi số nguyên $n$.\n"
        "\\item Thay $n = %s$ vào biểu thức rút gọn trên:\\\\"
        "$A = (%s + %s) + (%s + %s) + (%s + %s) = (%s) + (%s) + (%s) = %s$.\\\\"
        "Ta thấy $%s$ chia hết cho $3$ (vì phần số tự nhiên $%s$ chia hết cho $3$)."
        "\n\\end{enumEX}"
        % (a, b, c, a, b, c, 3 * k,
           3 * k, k, k, k,
           k, k, k, k,
           n0,
           n0, k, n0, k, n0, k, n0 + k, n0 + k, n0 + k, ans_n0,
           ans_n0, abs(ans_n0))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang5_p4_b3_c3_ds6(self):
    a = random.randint(25, 65)
    b = random.randint(12, 42)
    c = random.randint(15, 50)
    const_val = a - b + c
    x0 = -random.randint(15, 40)
    y0 = random.randint(12, 35)
    part1 = a - x0 + y0
    part2 = b - x0
    part3 = y0 - c

    noidungcauhoi = (
        "Cho biểu thức $P = (%s - x + y) - (%s - x) - (y - %s)$ với $x, y \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy bỏ dấu ngoặc, áp dụng tính chất giao hoán và kết hợp để chứng tỏ giá trị của $P$ không phụ thuộc vào giá trị của các biến $x$ và $y$.\n"
        "\\item Kiểm tra lại kết luận trên bằng cách thay trực tiếp $x = %s$ và $y = %s$ vào biểu thức ban đầu rồi tính.\n"
        "\\end{enumEX}"
        % (a, b, c, x0, y0)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc dấu ngoặc:\\\\"
        "$P = %s - x + y - %s + x - y + %s$.\\\\"
        "Nhóm các số hạng đối nhau và các hằng số:\\\\"
        "$P = (%s - %s + %s) + (-x + x) + (y - y) = %s + 0 + 0 = %s$.\\\\"
        "Vì $P$ luôn bằng $%s$ với mọi $x, y \\in \\mathbb{Z}$ nên giá trị của $P$ không phụ thuộc vào $x$ và $y$.\n"
        "\\item Thay $x = %s$ và $y = %s$ vào từng ngoặc của biểu thức ban đầu:\\\\"
        "$P = [%s - (%s) + %s] - [%s - (%s)] - (%s - %s)$\\\\"
        "$= %s - %s - (%s) = %s$, hoàn toàn trùng khớp với kết quả ở câu a)."
        "\n\\end{enumEX}"
        % (a, b, c,
           a, b, c, const_val, const_val, const_val,
           x0, y0,
           a, x0, y0, b, x0, y0, c,
           part1, part2, part3, part1 - part2 - part3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang10_p4_b3_c3_ds6(self):
    # Pick 4 numbers a, b, c, d such that a + d = 1000 and b + c = 500 or 600
    s_ad = random.choice([800, 1000, 1200])
    s_bc = random.choice([300, 400, 500])
    a = random.randint(250, 650)
    d = s_ad - a
    b = random.randint(120, 260)
    c = s_bc - b
    ans = s_ad - s_bc

    noidungcauhoi = (
        "Xét đẳng thức với các số nguyên $a, b, c, d$:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc dấu ngoặc và tính chất của phép cộng, hãy chứng minh rằng $(a - b) - (c - d) = (a + d) - (b + c)$.\n"
        "\\item Vận dụng đẳng thức vừa chứng minh để tính nhanh giá trị của biểu thức $E = (%s - %s) - (%s - %s)$.\n"
        "\\end{enumEX}"
        % (a, b, c, d)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Biến đổi vế trái bằng quy tắc bỏ dấu ngoặc:\\\\"
        "$(a - b) - (c - d) = a - b - c + d$.\\\\"
        "Đổi vị trí các số hạng kèm theo dấu rồi đặt dấu ngoặc (đặt dấu $-$ trước ngoặc chứa $b$ và $c$):\\\\"
        "$a - b - c + d = (a + d) - b - c = (a + d) - (b + c)$.\\\\"
        "Vậy đẳng thức được chứng minh.\n"
        "\\item Áp dụng đẳng thức trên với $a = %s$, $b = %s$, $c = %s$, $d = %s$:\\\\"
        "$E = (%s - %s) - (%s - %s) = (%s + %s) - (%s + %s) = %s - %s = %s$."
        "\n\\end{enumEX}"
        % (a, b, c, d,
           a, b, c, d, a, d, b, c, s_ad, s_bc, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

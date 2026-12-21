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

def bt_dang1_p4_b5_c3_ds6(self):
    b = random.choice([8, 9, 12, 15])
    q = random.randint(14, 26)
    while b == q:
        q = random.randint(14, 26)
    a = b * q
    noidungcauhoi = (
        "Cho phép chia hết các số tự nhiên: $%s : %s = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Không đặt tính chia lại, hãy suy ra kết quả của các phép chia sau và giải thích dấu của thương: $%s : (-%s)$; $(-%s) : %s$; $(-%s) : (-%s)$.\n"
        "\\item Từ phép chia trên, hãy chỉ ra hai ước nguyên âm của $-%s$ và hai bội nguyên âm của $-%s$ khác $-%s$.\n"
        "\\end{enumEX}"
        % (a, b, q, a, b, a, b, a, b, a, b, a)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc dấu của thương trong phép chia hết số nguyên:\\\\"
        "- $%s : (-%s) = -%s$ (số bị chia và số chia khác dấu nên thương âm).\\\\"
        "- $(-%s) : %s = -%s$ (số bị chia và số chia khác dấu nên thương âm).\\\\"
        "- $(-%s) : (-%s) = %s$ (hai số cùng dấu âm nên thương dương).\n"
        "\\item Hai ước nguyên âm của $-%s$ là $-%s$ và $-%s$ (ngoài ra còn có $-1$ và $-%s$).\\\\"
        "Hai bội nguyên âm của $-%s$ khác $-%s$ có thể chọn là $-%s$ và $-%s$ (vì $%s \\cdot (-1)$ và $%s \\cdot 2$ với số chia $-%s$: $(-%s) \\cdot 1 = -%s$, $(-%s) \\cdot 2 = -%s$)."
        "\n\\end{enumEX}"
        % (a, b, q, a, b, q, a, b, q,
           a, b, q, a,
           b, a, b, 2 * b, b, b, b, b, b, b, 2 * b)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

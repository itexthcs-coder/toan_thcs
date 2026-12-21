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

def bt_dang6_p4_b5_c3_ds6(self):
    m = random.choice([3, 4, 5])
    k1 = random.randint(2, 5)
    k2 = random.randint(3, 6)

    noidungcauhoi = (
        "Cho hai số nguyên $a$ và $b$ cùng chia hết cho $-%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy sử dụng định nghĩa phép chia hết ($a = (-%s) \\cdot p$, $b = (-%s) \\cdot q$ với $p, q \\in \\mathbb{Z}$) và tính chất phân phối để chứng tỏ tổng $a + b$ và hiệu $a - b$ đều chia hết cho $-%s$.\n"
        "\\item Từ đó giải thích vì sao biểu thức $A = %s \\cdot a - %s \\cdot b + (-%s)$ luôn chia hết cho cả $-%s$ và $%s$.\n"
        "\\end{enumEX}"
        % (m, m, m, m, k1, k2, 2 * m, m, m)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $a \\;\\vdots\\; (-%s)$ và $b \\;\\vdots\\; (-%s)$ nên tồn tại các số nguyên $p, q \\in \\mathbb{Z}$ sao cho $a = (-%s) \\cdot p$ và $b = (-%s) \\cdot q$.\\\\"
        "Khi đó:\\\\"
        "- $a + b = (-%s) \\cdot p + (-%s) \\cdot q = (-%s) \\cdot (p + q)$. Vì $p + q \\in \\mathbb{Z}$ nên $(a + b) \\;\\vdots\\; (-%s)$.\\\\"
        "- $a - b = (-%s) \\cdot p - (-%s) \\cdot q = (-%s) \\cdot (p - q)$. Vì $p - q \\in \\mathbb{Z}$ nên $(a - b) \\;\\vdots\\; (-%s)$.\n"
        "\\item Thay $a = (-%s) \\cdot p$ và $b = (-%s) \\cdot q$ vào $A$:\\\\"
        "$A = %s \\cdot (-%s) \\cdot p - %s \\cdot (-%s) \\cdot q + (-%s) \\cdot 2 = (-%s) \\cdot (%s \\cdot p - %s \\cdot q + 2)$.\\\\"
        "Do đó $A \\;\\vdots\\; (-%s)$, và vì ước đối của $-%s$ là $%s$ cũng là ước của $A$ nên $A$ chia hết cho cả $-%s$ và $%s$."
        "\n\\end{enumEX}"
        % (m, m, m, m,
           m, m, m, m,
           m, m, m, m,
           m, m, k1, m, k2, m, m, m, k1, k2,
           m, m, m, m, m)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang2_p4_b2_c1_ds6(self):
    a1, b1, c1, d1 = random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 4)
    n1 = a1 * 10000 + b1 * 1000 + c1 * 10 + d1  # hàng trăm = 0
    a2, b2, c2, d2 = random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 4)
    n2 = a2 * 100000 + b2 * 1000 + c2 * 100 + d2  # hàng chục nghìn = 0, hàng chục = 0

    noidungcauhoi = (
        """Trong hệ thập phân, cho hai số tự nhiên $A = %s$ và $B = %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy biểu diễn mỗi số $A$ và $B$ thành tổng giá trị các chữ số của nó.
\\item Cho số tự nhiên $C$ có biểu diễn là $(%s \\cdot 10\\,000) + (%s \\cdot 100) + %s$. Hãy viết số $C$ trong hệ thập phân và tính $C - A$ (hoặc $A - C$ nếu $A > C$).
\\end{enumEX}"""
        % (fmt_int_space(n1), fmt_int_space(n2), str(a2), str(b2), str(c2))
    )
    # Bảo đảm không gây bối rối: cho C xác định sao cho |C - A| rõ ràng:
    C_val = a2 * 10000 + b2 * 100 + c2
    diff = abs(C_val - n1)
    if C_val >= n1:
        cmp_expr = '%s - %s = %s' % (fmt_int_space(C_val), fmt_int_space(n1), fmt_int_space(diff))
    else:
        cmp_expr = '%s - %s = %s' % (fmt_int_space(n1), fmt_int_space(C_val), fmt_int_space(diff))

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Biểu diễn thành tổng giá trị các chữ số:
\\begin{itemize}
\\item $A = %s = (%s \\cdot 10\\,000) + (%s \\cdot 1\\,000) + (%s \\cdot 10) + %s$.
\\item $B = %s = (%s \\cdot 100\\,000) + (%s \\cdot 1\\,000) + (%s \\cdot 100) + %s$.
\\end{itemize}
\\item Ta có $C = (%s \\cdot 10\\,000) + (%s \\cdot 100) + %s = %s + %s + %s = %s$.\\\\
Hiệu giữa số lớn hơn và số nhỏ hơn trong hai số $A$ và $C$ là: $%s$.
\\end{enumEX}"""
        % (fmt_int_space(n1), str(a1), str(b1), str(c1), str(d1),
           fmt_int_space(n2), str(a2), str(b2), str(c2), str(d2),
           str(a2), str(b2), str(c2), fmt_int_space(a2 * 10000), str(b2 * 100), str(c2), fmt_int_space(C_val),
           cmp_expr)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

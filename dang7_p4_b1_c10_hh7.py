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

def bt_dang7_p4_b1_c10_hh7(self):
    k = random.choice([2, 3])
    b = random.randint(2, 5)
    a = random.randint(b + 1, b + 4)
    c = random.randint(2, 4)
    sxq1 = 2 * (a + b) * c
    v1 = a * b * c
    sxq2 = (k ** 2) * sxq1
    v2 = (k ** 3) * v1

    noidungcauhoi = (
        '''Cho hình hộp chữ nhật có ba kích thước ban đầu là $a, b, c$. Nếu tăng cả ba kích thước của hình hộp chữ nhật đó lên gấp $%s$ lần:
\\begin{enumEX}[a)]{1}
\\item Hãy giải thích vì sao diện tích xung quanh tăng gấp $%s$ lần và thể tích tăng gấp $%s$ lần.
\\item Áp dụng với $a = %s\\text{ cm}$, $b = %s\\text{ cm}$, $c = %s\\text{ cm}$, hãy tính diện tích xung quanh và thể tích của cả hình hộp chữ nhật ban đầu và hình hộp chữ nhật sau khi tăng kích thước.
\\end{enumEX}'''
        % (str(k), str(k * k), str(k ** 3), str(a), str(b), str(c))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Ba kích thước của hình hộp chữ nhật mới là $%sa, %sb, %sc$.\\\\
Diện tích xung quanh mới là $S'_{\\text{xq}} = 2(%sa + %sb) \\cdot %sc = %s \\cdot 2(a + b)c = %s S_{\\text{xq}}$, suy ra diện tích xung quanh tăng gấp $%s$ lần.\\\\
Thể tích mới là $V' = (%sa) \\cdot (%sb) \\cdot (%sc) = %s abc = %s V$, suy ra thể tích tăng gấp $%s$ lần.
\\item Với $a = %s\\text{ cm}$, $b = %s\\text{ cm}$, $c = %s\\text{ cm}$:
\\begin{itemize}
\\item Ban đầu: $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$; $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\item Sau khi tăng: $S'_{\\text{xq}} = %s \\cdot %s = %s\\text{ cm}^2$; $V' = %s \\cdot %s = %s\\text{ cm}^3$.
\\end{itemize}
\\end{enumEX}'''
        % (str(k), str(k), str(k), str(k), str(k), str(k), str(k * k), str(k * k), str(k * k), str(k), str(k), str(k), str(k ** 3), str(k ** 3), str(k ** 3), str(a), str(b), str(c), str(a), str(b), str(c), str(sxq1), str(a), str(b), str(c), str(v1), str(k * k), str(sxq1), str(sxq2), str(k ** 3), str(v1), str(v2))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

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

def bt_dang7_p4_b5_c1_ds6(self):
    b = random.choice([12, 15, 18, 20])
    r = random.randint(3, b - 4)
    vals = [x for x in range(10, 100) if x % b == r]
    vals_str = "; ".join(str(v) for v in vals)
    total = sum(vals)

    noidungcauhoi = (
        """Xét các số tự nhiên có hai chữ số mà khi chia cho $%s$ đều có số dư bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $S$ gồm tất cả các số tự nhiên thỏa mãn điều kiện trên.
\\item Tính tổng các phần tử của tập hợp $S$ một cách hợp lí.
\\end{enumEX}"""
        % (b, r)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Một số tự nhiên $x$ chia cho $%s$ dư $%s$ có dạng $x = %s \\cdot q + %s$ ($q \\in \\mathbb{N}$).\\\\
Thử lần lượt các giá trị $q$ sao cho $10 \\le %s q + %s \\le 99$, ta thu được các số:\\\\
$%s$.\\\\
Vậy $S = \\{%s\\}$.
\\item Tập hợp $S$ gồm $%s$ số tự nhiên cách đều nhau $%s$ đơn vị.\\\\
Tổng các phần tử của $S$ là: $\\dfrac{(%s + %s) \\cdot %s}{2} = %s$.
\\end{enumEX}"""
        % (b, r, b, r, b, r, vals_str, vals_str, len(vals), b, vals[0], vals[-1], len(vals), total)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

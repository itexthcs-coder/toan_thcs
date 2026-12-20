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
def bt_dang8_p4_b3_c1_ds6(self):
    c = random.randint(2, 5)
    a = c + random.randint(1, 2)
    d = a + random.randint(2, 4)
    b = d + random.randint(2, 3)

    A_list = list(range(a, b))
    B_list = list(range(c + 1, d + 1))
    C_list = list(range(a, d + 1))

    A_str = "; ".join(str(v) for v in A_list)
    B_str = "; ".join(str(v) for v in B_list)
    C_str = "; ".join(str(v) for v in C_list)

    noidungcauhoi = (
        """Cho hai tập hợp $A = \\{x \\in \\mathbb{N} \\mid %s \\le x < %s\\}$ và $B = \\{x \\in \\mathbb{N}^* \\mid %s < x \\le %s\\}$.
\\begin{enumEX}[a)]{1}
\\item Viết hai tập hợp $A$ và $B$ bằng cách liệt kê các phần tử.
\\item Gọi $C$ là tập hợp gồm các số tự nhiên vừa thuộc $A$ vừa thuộc $B$. Hãy liệt kê các phần tử của $C$ và viết tập hợp $C$ bằng cách chỉ ra tính chất đặc trưng có sử dụng kí hiệu "$\\le$".
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(d))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Liệt kê các phần tử của từng tập hợp:\\
$A = \\{%s\\}$;\\
$B = \\{%s\\}$.
\\item Các phần tử vừa thuộc $A$ vừa thuộc $B$ phải thỏa mãn đồng thời $%s \\le x < %s$ và $%s < x \\le %s$, suy ra $%s \\le x \\le %s$.\\
Vậy viết theo cách liệt kê: $C = \\{%s\\}$.\\
Viết theo cách chỉ ra tính chất đặc trưng: $C = \\{x \\in \\mathbb{N} \\mid %s \\le x \\le %s\\}$.
\\end{enumEX}"""
        % (A_str, B_str, str(a), str(b), str(c), str(d), str(a), str(d), C_str, str(a), str(d))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

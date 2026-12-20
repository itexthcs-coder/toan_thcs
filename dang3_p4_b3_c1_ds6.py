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
def bt_dang3_p4_b3_c1_ds6(self):
    c = random.randint(4, 6)
    a = random.randint(2, c - 1)
    b = random.randint(c + 3, c + 6)
    M_list = list(range(a, b))
    K_list = list(range(1, c + 1))
    L_list = list(range(0, c + 1))
    inter_list = list(range(a, c + 1))

    M_str = "; ".join(str(v) for v in M_list)
    K_str = "; ".join(str(v) for v in K_list)
    L_str = "; ".join(str(v) for v in L_list)
    inter_str = "; ".join(str(v) for v in inter_list)

    noidungcauhoi = (
        """Cho ba tập hợp sau:\\
$M = \\{x \\in \\mathbb{N} \\mid %s \\le x < %s\\}$; \\quad $K = \\{x \\in \\mathbb{N}^* \\mid x \\le %s\\}$; \\quad $L = \\{x \\in \\mathbb{N} \\mid x \\le %s\\}$.
\\begin{enumEX}[a)]{1}
\\item Liệt kê các phần tử của mỗi tập hợp $M, K, L$.
\\item Giải thích vì sao tập hợp $L$ có nhiều hơn tập hợp $K$ đúng $1$ phần tử, và liệt kê các phần tử vừa thuộc $M$ vừa thuộc $L$.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(c))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các số tự nhiên thỏa mãn điều kiện của từng tập hợp là:\\
$M = \\{%s\\}$;\\
$K = \\{%s\\}$ (vì $x \\in \\mathbb{N}^*$ nên $x \\neq 0$);\\
$L = \\{%s\\}$ (vì $x \\in \\mathbb{N}$ nên có thêm số $0$).
\\item Hai tập hợp $K$ và $L$ có cùng điều kiện $x \\le %s$, nhưng tập hợp $L$ lấy các phần tử trong $\\mathbb{N}$ nên chứa thêm phần tử $0$, còn tập hợp $K$ lấy trong $\\mathbb{N}^*$ nên không chứa $0$.\\
Do đó $L$ có $%s$ phần tử, nhiều hơn $K$ ($%s$ phần tử) đúng $1$ phần tử là số $0$.\\
Các phần tử vừa thuộc $M$ vừa thuộc $L$ phải thỏa mãn đồng thời $%s \\le x < %s$ và $x \\le %s$, tức là $%s \\le x \\le %s$, gồm các số: $%s$.
\\end{enumEX}"""
        % (
            M_str, K_str, L_str,
            str(c), str(len(L_list)), str(len(K_list)),
            str(a), str(b), str(c), str(a), str(c), inter_str,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

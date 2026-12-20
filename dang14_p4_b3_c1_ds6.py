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
def bt_dang14_p4_b3_c1_ds6(self):
    # Pick S in {6, 7, 8, 9} and range [m, n) covering 3 or 4 numbers with digit sum S
    d_low = random.randint(2, 4)
    S = random.randint(d_low + 2, d_low + 5)
    m = d_low * 10 + 1
    n = (d_low + 4) * 10
    sols = [x for x in range(m, n) if (x // 10 + x % 10 == S)]
    sols_desc = sorted(sols, reverse=True)
    sols_str = "; ".join(str(v) for v in sols_desc)
    x_min = min(sols)
    x_max = max(sols)
    pre_min = x_min - 1
    next_max = x_max + 1
    in_pre = (m <= pre_min < n)
    in_next = (m <= next_max < n)

    noidungcauhoi = (
        """Cho tập hợp $T$ gồm các số tự nhiên $x$ có hai chữ số thỏa mãn $%s \\le x < %s$ và tổng hai chữ số của $x$ bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Tìm tất cả các phần tử của tập hợp $T$ và sắp xếp chúng theo thứ tự giảm dần.
\\item Tìm số liền trước của phần tử nhỏ nhất trong $T$ và số liền sau của phần tử lớn nhất trong $T$; kiểm tra xem hai số mới đó có thỏa mãn điều kiện $%s \\le y < %s$ hay không.
\\end{enumEX}"""
        % (str(m), str(n), str(S), str(m), str(n))
    )

    detail = "; ".join(["$%s$ (vì $%s + %s = %s$)" % (str(v), str(v // 10), str(v % 10), str(S)) for v in sols_desc])
    pre_msg = "thuộc khoảng" if in_pre else "không thuộc khoảng"
    next_msg = "thuộc khoảng" if in_next else "không thuộc khoảng"

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì $%s \\le x < %s$ nên chữ số hàng chục của $x$ chỉ có thể thuộc $\\{%s; %s; %s; %s\\}$.\\
Thử từng trường hợp để tổng hai chữ số bằng $%s$, ta được các số:\\
%s.\\
Sắp xếp theo thứ tự giảm dần ta được: $%s$.
\\item Phần tử nhỏ nhất trong $T$ là $%s$, số liền trước của nó là $%s$. Vì $%s \\le %s < %s$ là %s nên $%s$ %s $%s \\le y < %s$.\\
Phần tử lớn nhất trong $T$ là $%s$, số liền sau của nó là $%s$. Vì $%s \\le %s < %s$ là %s nên $%s$ %s $%s \\le y < %s$.
\\end{enumEX}"""
        % (
            str(m), str(n), str(d_low), str(d_low + 1), str(d_low + 2), str(d_low + 3),
            str(S), detail, sols_str,
            str(x_min), str(pre_min), str(m), str(pre_min), str(n), "đúng" if in_pre else "sai", str(pre_min), pre_msg, str(m), str(n),
            str(x_max), str(next_max), str(m), str(next_max), str(n), "đúng" if in_next else "sai", str(next_max), next_msg, str(m), str(n),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

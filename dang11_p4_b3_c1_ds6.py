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
def bt_dang11_p4_b3_c1_ds6(self):
    a = random.randint(15, 60)
    k = random.choice([2, 3])
    x_start = random.randint(3, 6)
    x_end = x_start + random.randint(2, 3)
    p = k * x_start
    q = k * x_end + 1
    xs = list(range(x_start, x_end + 1))
    xs_str = "; ".join(str(v) for v in xs)

    noidungcauhoi = (
        """Xét tính chất liên tiếp và bất đẳng thức trong tập hợp các số tự nhiên:
\\begin{enumEX}[a)]{1}
\\item Tìm tất cả các số tự nhiên $x$ thỏa mãn $%s < x < %s$ và tất cả các số tự nhiên $y$ thỏa mãn $%s \\le y \\le %s$. Giải thích ngắn gọn.
\\item Tìm tập hợp $P$ gồm tất cả các số tự nhiên $z$ thỏa mãn $%s < %sz + 1 \\le %s$.
\\end{enumEX}"""
        % (str(a), str(a + 1), str(a), str(a + 1), str(p), str(k), str(q))
    )

    detail_lines = []
    for z in range(max(0, x_start - 1), x_end + 2):
        val = k * z + 1
        if p < val <= q:
            detail_lines.append("Với $z = %s$ thì $%s \\cdot %s + 1 = %s$ (thỏa mãn vì $%s < %s \\le %s$)." % (str(z), str(k), str(z), str(val), str(p), str(val), str(q)))
        elif val <= p:
            detail_lines.append("Với $z = %s$ thì $%s \\cdot %s + 1 = %s \\le %s$ (loại)." % (str(z), str(k), str(z), str(val), str(p)))
        else:
            detail_lines.append("Với $z = %s$ thì $%s \\cdot %s + 1 = %s > %s$ (loại)." % (str(z), str(k), str(z), str(val), str(q)))
    detail_str = "\\\\\n".join(detail_lines)

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì $%s$ và $%s$ là hai số tự nhiên liên tiếp nên không có số tự nhiên nào nằm giữa $%s$ và $%s$. Do đó không có số tự nhiên $x$ nào thỏa mãn $%s < x < %s$.\\
Với điều kiện $%s \\le y \\le %s$, vì có dấu bằng ở hai đầu nên $y$ nhận giá trị là $%s$ hoặc $%s$.
\\item Thử lần lượt các giá trị $z \\in \\mathbb{N}$:\\
%s\\
Vậy tập hợp cần tìm là $P = \\{%s\\}$.
\\end{enumEX}"""
        % (
            str(a), str(a + 1), str(a), str(a + 1), str(a), str(a + 1),
            str(a), str(a + 1), str(a), str(a + 1),
            detail_str, xs_str,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

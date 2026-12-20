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
def bt_dang6_p4_b3_c1_ds6(self):
    h = random.randint(2, 7)
    d_low = random.randint(1, 3)
    d_high = d_low + random.randint(2, 4)
    u1 = random.randint(4, 8)
    u2 = random.randint(1, u1 - 1)
    low_num = h * 100 + d_low * 10 + u1
    high_num = h * 100 + d_high * 10 + u2
    x_list = list(range(d_low + 1, d_high))
    x_str = "; ".join(str(v) for v in x_list)
    x_max = max(x_list)
    # y in question b: h*100 + x_max*10 + y > h*100 + x_max*10 + 5 and <= h*100 + (x_max+1)*10 + 2
    y_min = random.randint(4, 6)
    y_list = list(range(y_min + 1, 10))
    y_str = "; ".join(str(v) for v in y_list)

    noidungcauhoi = (
        """Cho các số tự nhiên có dạng $\\overline{%sx3}$ và $\\overline{%s%sy}$ (với $x, y$ là các chữ số).
\\begin{enumEX}[a)]{1}
\\item Tìm tất cả các chữ số $x$ thỏa mãn bất đẳng thức kép: $%s < \\overline{%sx3} < %s$.
\\item Với $x$ là chữ số lớn nhất tìm được ở câu a), hãy tìm tất cả các chữ số $y$ sao cho $\\overline{%s%s%s} < \\overline{%s%sy} \\le %s$.
\\end{enumEX}"""
        % (
            str(h), str(h), str(x_max),
            str(low_num), str(h), str(high_num),
            str(h), str(x_max), str(y_min), str(h), str(x_max), str(h * 100 + (x_max + 1) * 10 + 2),
        )
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ba số $%s$; $\\overline{%sx3}$ và $%s$ đều có chữ số hàng trăm là $%s$.\\
So sánh chữ số hàng chục, ta cần có $%s \\le x \\le %s$.\\
- Nếu $x = %s$: số $\\overline{%s%s3} = %s < %s$ (không thỏa mãn vì hàng đơn vị $3 < %s$).\\
- Nếu $x = %s$: số $\\overline{%s%s3} = %s > %s$ (không thỏa mãn vì hàng đơn vị $3 > %s$).\\
- Với $%s < x < %s$, tức là $x \\in \\{%s\\}$, cả hai bất đẳng thức đều đúng.\\
Vậy tập các chữ số $x$ thỏa mãn là $\\{%s\\}$.
\\item Chữ số lớn nhất tìm được ở câu a) là $x = %s$. Khi đó điều kiện ở câu b) là $%s < \\overline{%s%sy} \\le %s$.\\
Vì $y$ là chữ số ($0 \\le y \\le 9$) và $\\overline{%s%sy} < %s$ luôn đúng với mọi $y \\le 9$, nên ta chỉ cần $y > %s$.\\
Vậy các chữ số $y$ thỏa mãn là: $%s$.
\\end{enumEX}"""
        % (
            str(low_num), str(h), str(high_num), str(h),
            str(d_low), str(d_high),
            str(d_low), str(h), str(d_low), str(h * 100 + d_low * 10 + 3), str(low_num), str(u1),
            str(d_high), str(h), str(d_high), str(h * 100 + d_high * 10 + 3), str(high_num), str(u2),
            str(d_low), str(d_high), x_str, x_str,
            str(x_max), str(h * 100 + x_max * 10 + y_min), str(h), str(x_max), str(h * 100 + (x_max + 1) * 10 + 2),
            str(h), str(x_max), str(h * 100 + (x_max + 1) * 10 + 2), str(y_min),
            y_str,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

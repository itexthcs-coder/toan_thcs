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
def bt_dang10_p4_b3_c1_ds6(self):
    a = random.randint(1, 5)
    b = random.randint(a + 2, 9)
    s1 = a * 100 + 0 * 10 + b
    s2 = a * 100 + b * 10 + 0
    s3 = b * 100 + 0 * 10 + a
    s4 = b * 100 + a * 10 + 0
    truoc_min = s1 - 1
    sau_max = s4 + 1
    hieu = sau_max - truoc_min

    noidungcauhoi = (
        """Từ ba chữ số $0; %s; %s$, lập các số tự nhiên có ba chữ số khác nhau.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $S$ gồm tất cả các số lập được và sắp xếp các phần tử của $S$ theo thứ tự từ bé đến lớn.
\\item Tìm số liền trước của số nhỏ nhất trong $S$ và số liền sau của số lớn nhất trong $S$, rồi tính hiệu giữa hai số vừa tìm được.
\\end{enumEX}"""
        % (str(a), str(b))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì chữ số hàng trăm phải khác $0$ nên chữ số hàng trăm chỉ có thể là $%s$ hoặc $%s$.\\
Ta lập được bốn số tự nhiên có ba chữ số khác nhau là: $%s; %s; %s; %s$.\\
Do đó $S = \\{%s; %s; %s; %s\\}$.\\
Sắp xếp theo thứ tự từ bé đến lớn: $%s < %s < %s < %s$.
\\item Trong $S$, số nhỏ nhất là $%s$ nên số liền trước của nó là $%s - 1 = %s$.\\
Số lớn nhất trong $S$ là $%s$ nên số liền sau của nó là $%s + 1 = %s$.\\
Hiệu giữa hai số vừa tìm được là: $%s - %s = %s$.
\\end{enumEX}"""
        % (
            str(a), str(b),
            str(s1), str(s2), str(s3), str(s4),
            str(s1), str(s2), str(s3), str(s4),
            str(s1), str(s2), str(s3), str(s4),
            str(s1), str(s1), str(truoc_min),
            str(s4), str(s4), str(sau_max),
            str(sau_max), str(truoc_min), str(hieu),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

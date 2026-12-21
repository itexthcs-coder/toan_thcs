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

def bt_dang20_p4_b6_c1_ds6(self):
    turn_base = random.choice([2, 3])
    # Hour 1: turn_base people; each turn every person tells turn_base new people -> turn k has turn_base^k new people
    # Wait: let's keep base = 2 (each person tells 2 new people), start with 1 person at turn 0, turn 1 has 2^1, ..., turn n has 2^n!
    n = random.choice([5, 6])
    rows = []
    for i in range(1, n + 1):
        rows.append("Lượt %s & $2^{%s}$ & $%s$ \\\\\\hline" % (i, i, 2 ** i))
    tong = sum(2 ** i for i in range(1, n + 1))

    noidungcauhoi = (
        """Nhà trường phát động phong trào bảo vệ môi trường: ban đầu thầy Tổng phụ trách thông báo cho $2$ học sinh nòng cốt (lượt $1$); ở lượt $2$, mỗi bạn này báo cho $2$ bạn khác; cứ tiếp tục như vậy, ở mỗi lượt sau, mỗi bạn vừa nhận thông báo lại báo cho $2$ bạn mới chưa biết tin.
\\begin{enumEX}[a)]{1}
\\item Lập bảng thống kê số học sinh mới nhận được thông báo ở mỗi lượt từ lượt $1$ đến lượt $%s$ (viết cả dưới dạng lũy thừa của $2$ và giá trị cụ thể).
\\item Tính tổng số học sinh đã nhận được thông báo sau khi kết thúc lượt thứ $%s$ (không kể thầy Tổng phụ trách).
\\end{enumEX}"""
        % (n, n)
    )

    table_rows = "\n".join(rows)
    terms_pow = " + ".join(["2"] + ["2^{%s}" % i for i in range(2, n + 1)])
    terms_val = " + ".join([str(2 ** i) for i in range(1, n + 1)])
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Bảng thống kê số học sinh mới nhận thông báo qua từng lượt:
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
\\textbf{Lượt} & \\textbf{Dạng lũy thừa} & \\textbf{Số học sinh mới} \\\\
\\hline
%s
\\end{tabular}
\\end{center}
\\item Tổng số học sinh đã nhận thông báo sau $%s$ lượt là:\\\\
$S = %s = %s = %s$ (học sinh).
\\end{enumEX}"""
        % (table_rows, n, terms_pow, terms_val, tong)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

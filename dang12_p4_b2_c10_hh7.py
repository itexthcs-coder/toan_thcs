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

def bt_dang12_p4_b2_c10_hh7(self):
    # Đáy tam giác vuông (a, b, c), chiều cao h
    triples = [(6, 8, 10), (5, 12, 13), (9, 12, 15)]
    a, b, c = random.choice(triples)
    h = random.choice([10, 12, 15, 20])
    # Tăng cạnh đáy lên k lần (2 hoặc 3) và giảm chiều cao đi p% (chẵn đẹp)
    k = random.choice([2, 3])
    p = random.choice([20, 40, 50])
    # Đảm bảo h * (100 - p) / 100 nguyên hoặc .5 đẹp
    if (h * (100 - p)) % 100 != 0 and (h * (100 - p)) % 50 != 0:
        h = 10
    h_new = Fraction(h * (100 - p), 100)
    a_new, b_new, c_new = a * k, b * k, c * k
    v1 = Fraction(a * b, 2) * h
    v2 = Fraction(a_new * b_new, 2) * h_new
    ratio = Fraction(v2, v1)
    pct_tang = (ratio - 1) * 100

    noidungcauhoi = (
        """Cho hình lăng trụ đứng tam giác có đáy là tam giác vuông với hai cạnh góc vuông $%s\\text{ cm}$, $%s\\text{ cm}$, cạnh huyền $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$. Nếu ta giữ nguyên hình dạng tam giác đáy nhưng tăng độ dài mỗi cạnh đáy lên gấp $%s$ lần, đồng thời giảm chiều cao đi $%s\\%%$ thì được một hình lăng trụ đứng mới.
\\begin{enumEX}[a)]{1}
\\item Tính thể tích và diện tích xung quanh của hình lăng trụ đứng ban đầu và hình lăng trụ đứng mới.
\\item Hỏi thể tích của hình lăng trụ đứng mới gấp bao nhiêu lần và tăng bao nhiêu phần trăm so với thể tích hình ban đầu?
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h), str(k), str(p))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item \\textbf{Hình lăng trụ đứng ban đầu:}
\\begin{itemize}
\\item Diện tích xung quanh: $S_{\\text{xq1}} = (%s + %s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Thể tích: $V_1 = \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{itemize}
\\textbf{Hình lăng trụ đứng mới:}
\\begin{itemize}
\\item Ba cạnh đáy mới là: $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$ (tam giác đáy mới vẫn vuông do tỉ lệ ba cạnh không đổi).
\\item Chiều cao mới là: $h_2 = %s \\cdot (100\\%% - %s\\%%) = %s\\text{ (cm)}$.
\\item Diện tích xung quanh mới: $S_{\\text{xq2}} = (%s + %s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Thể tích mới: $V_2 = \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{itemize}
\\item Tỉ số thể tích của hình mới so với hình ban đầu là:\\\\
$\\dfrac{V_2}{V_1} = \\dfrac{%s}{%s} = %s$.\\\\
Vậy thể tích hình mới gấp $%s$ lần và tăng thêm là: $\\left(%s - 1\\right) \\cdot 100\\%% = %s\\%%$ so với thể tích hình ban đầu.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h), str((a + b + c) * h),
           str(a), str(b), str(h), fmt_num(v1),
           str(a_new), str(b_new), str(c_new),
           str(h), str(p), fmt_num(h_new),
           str(a_new), str(b_new), str(c_new), fmt_num(h_new), fmt_num((a_new + b_new + c_new) * h_new),
           str(a_new), str(b_new), fmt_num(h_new), fmt_num(v2),
           fmt_num(v2), fmt_num(v1), fmt_num(ratio),
           fmt_num(ratio), fmt_num(ratio), fmt_num(pct_tang))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

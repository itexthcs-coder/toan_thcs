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

def bt_dang19_p4_b5_c1_ds6(self):
    l1 = random.randint(12, 22)
    l2 = random.randint(8, 16)
    w = random.randint(8, 14)
    g1 = random.choice([45, 50, 60])
    g2 = random.choice([75, 80, 90])
    s1 = l1 * w
    s2 = l2 * w
    tong_s = (l1 + l2) * w
    tong_tien = s1 * g1 + s2 * g2

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0)--(6.4,0)--(6.4,2.8)--(0,2.8)--cycle;
\\draw[line width=1pt] (3.8,0)--(3.8,2.8);
\\node[above] at (1.9,2.8) {$%s\\text{ m}$};
\\node[above] at (5.1,2.8) {$%s\\text{ m}$};
\\node[left] at (0,1.4) {$%s\\text{ m}$};
\\node at (1.9,1.4) {Trồng cỏ};
\\node at (5.1,1.4) {Lát đá};
\\end{tikzpicture}
\\end{center}""" % (str(l1), str(l2), str(w))

    noidungcauhoi = (
        """Một khu sân vườn hình chữ nhật được chia thành hai phần: phần trồng cỏ và phần lát đá có kích thước như hình vẽ dưới đây: %s
\\begin{enumEX}[a)]{1}
\\item Tính tổng diện tích toàn bộ khu sân vườn bằng cách áp dụng tính chất phân phối của phép nhân.
\\item Biết chi phí trồng cỏ là $%s\\,000$ đồng/$\\text{m}^2$ và chi phí lát đá là $%s\\,000$ đồng/$\\text{m}^2$. Tính tổng số tiền chi trả cho cả khu sân vườn.
\\end{enumEX}"""
        % (tikz, g1, g2)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng diện tích khu sân vườn là:\\\\
$S = %s \\cdot %s + %s \\cdot %s = (%s + %s) \\cdot %s = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.
\\item Diện tích phần trồng cỏ là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$; chi phí trồng cỏ là: $%s \\cdot %s\\,000 = %s$ (đồng).\\\\
Diện tích phần lát đá là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$; chi phí lát đá là: $%s \\cdot %s\\,000 = %s$ (đồng).\\\\
Tổng số tiền chi trả cho cả khu sân vườn là: $%s + %s = %s$ (đồng).
\\end{enumEX}"""
        % (
            l1, w, l2, w, l1, l2, w, l1 + l2, w, tong_s,
            l1, w, s1, s1, g1, fmt_int_space(s1 * g1 * 1000),
            l2, w, s2, s2, g2, fmt_int_space(s2 * g2 * 1000),
            fmt_int_space(s1 * g1 * 1000), fmt_int_space(s2 * g2 * 1000), fmt_int_space(tong_tien * 1000),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

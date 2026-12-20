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

def bt_dang9_p4_b5_c1_ds6(self):
    a = random.randint(12, 25)
    b = random.randint(4, 9)
    c = random.randint(10, 22)
    d = random.randint(3, 8)
    s1, s2, s3, s4 = a * c, b * c, a * d, b * d
    total = (a + b) * (c + d)

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0)--(6,0)--(6,3.6)--(0,3.6)--cycle;
\\draw[line width=1pt] (3.8,0)--(3.8,3.6) (0,1.4)--(6,1.4);
\\node[above] at (1.9,3.6) {$%s$};
\\node[above] at (4.9,3.6) {$%s$};
\\node[left] at (0,2.5) {$%s$};
\\node[left] at (0,0.7) {$%s$};
\\node at (1.9,2.5) {(1)};
\\node at (4.9,2.5) {(2)};
\\node at (1.9,0.7) {(3)};
\\node at (4.9,0.7) {(4)};
\\end{tikzpicture}
\\end{center}""" % (str(a), str(b), str(c), str(d))

    noidungcauhoi = (
        """Một hình chữ nhật lớn được chia thành bốn hình chữ nhật nhỏ (1), (2), (3), (4) có kích thước (cùng đơn vị đo) như hình vẽ sau: %s
\\begin{enumEX}[a)]{1}
\\item Tính diện tích của từng hình chữ nhật nhỏ (1), (2), (3), (4) rồi tính tổng diện tích của cả hình chữ nhật lớn.
\\item Tính diện tích hình chữ nhật lớn trực tiếp theo công thức $(%s + %s) \\cdot (%s + %s)$ và so sánh với kết quả ở câu a) để minh họa tính chất phân phối của phép nhân.
\\end{enumEX}"""
        % (tikz, a, b, c, d)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Diện tích từng hình chữ nhật nhỏ là:\\\\
- Hình (1): $%s \\cdot %s = %s$; \\quad Hình (2): $%s \\cdot %s = %s$;\\\\
- Hình (3): $%s \\cdot %s = %s$; \\quad Hình (4): $%s \\cdot %s = %s$.\\\\
Tổng diện tích bốn mảnh là: $%s + %s + %s + %s = %s$.
\\item Chiều dài và chiều rộng của hình chữ nhật lớn là $%s + %s = %s$ và $%s + %s = %s$.\\\\
Diện tích hình chữ nhật lớn là: $(%s + %s) \\cdot (%s + %s) = %s \\cdot %s = %s$.\\\\
Hai kết quả bằng nhau và cùng bằng $%s$, minh họa công thức $(a + b)(c + d) = ac + bc + ad + bd$.
\\end{enumEX}"""
        % (
            a, c, s1, b, c, s2, a, d, s3, b, d, s4,
            s1, s2, s3, s4, total,
            a, b, a + b, c, d, c + d,
            a, b, c, d, a + b, c + d, total, total,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

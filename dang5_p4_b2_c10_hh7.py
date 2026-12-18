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

def bt_dang5_p4_b2_c10_hh7(self):
    triples = [(6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
    a, b, c = random.choice(triples)
    h = random.randint(9, 20)
    s_day = Fraction(a * b, 2)
    v = s_day * h
    chu_vi = a + b + c
    sxq = chu_vi * h
    stp = sxq + 2 * s_day

    noidungcauhoi = (
        """Một hình lăng trụ đứng tam giác có đáy là tam giác vuông với hai cạnh góc vuông lần lượt bằng $%s\\text{ cm}$ và $%s\\text{ cm}$, cạnh huyền bằng $%s\\text{ cm}$. Biết thể tích của hình lăng trụ đứng đó là $%s\\text{ cm}^3$.
\\begin{enumEX}[a)]{1}
\\item Tính diện tích mặt đáy và chiều cao của hình lăng trụ đứng.
\\item Tính diện tích xung quanh và diện tích toàn phần của hình lăng trụ đứng đó.
\\end{enumEX}"""
        % (str(a), str(b), str(c), fmt_num(v))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Diện tích mặt đáy (tam giác vuông) của hình lăng trụ đứng là:\\\\
$S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Từ công thức $V = S_{\\text{đáy}} \\cdot h$, ta suy ra chiều cao của hình lăng trụ đứng là:\\\\
$h = \\dfrac{V}{S_{\\text{đáy}}} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.
\\item Chu vi mặt đáy của hình lăng trụ đứng là: $C = %s + %s + %s = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình lăng trụ đứng là: $S_{\\text{xq}} = C \\cdot h = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình lăng trụ đứng là: $S_{\\text{tp}} = S_{\\text{xq}} + 2S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}"""
        % (str(a), str(b), fmt_num(s_day),
           fmt_num(v), fmt_num(s_day), str(h),
           str(a), str(b), str(c), str(chu_vi),
           str(chu_vi), str(h), str(sxq),
           str(sxq), fmt_num(s_day), fmt_num(stp))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

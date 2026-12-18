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

def bt_dang7_p4_b2_c10_hh7(self):
    m = random.randint(2, 5)
    a = 3 * m
    b = 4 * m
    c = 5 * m
    h = random.randint(7, 15)
    chu_vi = a + b + c
    sxq = chu_vi * h
    s_day = Fraction(a * b, 2)
    stp = sxq + 2 * s_day
    v = s_day * h

    noidungcauhoi = (
        """Một hình lăng trụ đứng tam giác có chiều cao bằng $%s\\text{ cm}$ và diện tích xung quanh bằng $%s\\text{ cm}^2$. Biết mặt đáy là tam giác vuông có độ dài ba cạnh lần lượt tỉ lệ với $3 : 4 : 5$.
\\begin{enumEX}[a)]{1}
\\item Tính độ dài ba cạnh của tam giác đáy.
\\item Tính diện tích toàn phần và thể tích của hình lăng trụ đứng đã cho.
\\end{enumEX}"""
        % (str(h), str(sxq))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Chu vi một mặt đáy của hình lăng trụ đứng là:\\\\
$C = \\dfrac{S_{\\text{xq}}}{h} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\
Gọi độ dài ba cạnh của tam giác đáy lần lượt là $a, b, c\\text{ (cm)}$ ($0 < a < b < c$).\\\\
Vì ba cạnh tỉ lệ với $3 : 4 : 5$ nên ta có $\\dfrac{a}{3} = \\dfrac{b}{4} = \\dfrac{c}{5} = k$ (với $k > 0$), hay $a = 3k$, $b = 4k$, $c = 5k$.\\\\
Theo chu vi tam giác đáy: $3k + 4k + 5k = %s \\Rightarrow 12k = %s \\Rightarrow k = %s$.\\\\
Suy ra ba cạnh của tam giác vuông đáy là: $a = %s\\text{ cm}$, $b = %s\\text{ cm}$ (hai cạnh góc vuông) và $c = %s\\text{ cm}$ (cạnh huyền).
\\item Diện tích một mặt đáy tam giác vuông là:\\\\
$S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình lăng trụ đứng là:\\\\
$S_{\\text{tp}} = S_{\\text{xq}} + 2 S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình lăng trụ đứng là:\\\\
$V = S_{\\text{đáy}} \\cdot h = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(sxq), str(h), str(chu_vi),
           str(chu_vi), str(chu_vi), str(m),
           str(a), str(b), str(c),
           str(a), str(b), fmt_num(s_day),
           str(sxq), fmt_num(s_day), fmt_num(stp),
           fmt_num(s_day), str(h), fmt_num(v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

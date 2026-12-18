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

def bt_dang8_p4_b2_c10_hh7(self):
    # Hình thoi cạnh c_thoi với nửa đường chéo (dx, dy)
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    hx, hy, c_thoi = random.choice(triples)
    d1 = 2 * hx
    d2 = 2 * hy
    h = random.randint(8, 18)
    chu_vi = 4 * c_thoi
    sxq = chu_vi * h
    s_day = Fraction(d1 * d2, 2)
    stp = sxq + 2 * s_day
    v = s_day * h

    noidungcauhoi = (
        """Một hình lăng trụ đứng tứ giác có đáy là hình thoi cạnh $%s\\text{ cm}$, độ dài hai đường chéo của hình thoi lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$. Biết diện tích xung quanh của hình lăng trụ đứng là $%s\\text{ cm}^2$.
\\begin{enumEX}[a)]{1}
\\item Tính chu vi mặt đáy và chiều cao của hình lăng trụ đứng.
\\item Tính diện tích toàn phần và thể tích của hình lăng trụ đứng tứ giác đó.
\\end{enumEX}"""
        % (str(c_thoi), str(d1), str(d2), str(sxq))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Chu vi mặt đáy (hình thoi cạnh $%s\\text{ cm}$) là:\\\\
$C = 4 \\cdot %s = %s\\text{ (cm)}$.\\\\
Từ công thức $S_{\\text{xq}} = C \\cdot h$, ta suy ra chiều cao của hình lăng trụ đứng là:\\\\
$h = \\dfrac{S_{\\text{xq}}}{C} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.
\\item Diện tích mặt đáy hình thoi là:\\\\
$S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình lăng trụ đứng là:\\\\
$S_{\\text{tp}} = S_{\\text{xq}} + 2 S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình lăng trụ đứng là:\\\\
$V = S_{\\text{đáy}} \\cdot h = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(c_thoi), str(c_thoi), str(chu_vi),
           str(sxq), str(chu_vi), str(h),
           str(d1), str(d2), fmt_num(s_day),
           str(sxq), fmt_num(s_day), fmt_num(stp),
           fmt_num(s_day), str(h), fmt_num(v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

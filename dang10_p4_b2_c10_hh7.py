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

def bt_dang10_p4_b2_c10_hh7(self):
    triples = [(6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
    a, b, c = random.choice(triples)
    h = random.randint(10, 18)
    v_one = Fraction(a * b, 2) * h
    v_both = 2 * v_one
    # Cách 1: ghép theo mặt bên cạnh huyền c => hình hộp chữ nhật a x b x h
    stp1 = 2 * (a * b + (a + b) * h)
    # Cách 2: ghép theo mặt bên cạnh góc vuông a => lăng trụ đứng tam giác cân cạnh c, c, 2b
    stp2 = 2 * a * b + (2 * c + 2 * b) * h
    hieu = stp2 - stp1

    noidungcauhoi = (
        """Có hai hình lăng trụ đứng tam giác vuông giống hệt nhau, mỗi hình có đáy là tam giác vuông với hai cạnh góc vuông $a = %s\\text{ cm}$, $b = %s\\text{ cm}$, cạnh huyền $c = %s\\text{ cm}$ và chiều cao $h = %s\\text{ cm}$. Người ta thực hiện ghép sát hai hình này theo hai cách:
\\begin{itemize}
\\item \\textbf{Cách 1:} Ghép khít hai mặt bên ứng với cạnh huyền $c$ để tạo thành một hình hộp chữ nhật.
\\item \\textbf{Cách 2:} Ghép khít hai mặt bên ứng với cạnh góc vuông $a$ để tạo thành một hình lăng trụ đứng tam giác cân.
\\end{itemize}
\\begin{enumEX}[a)]{1}
\\item Tính thể tích của hình tạo thành trong mỗi cách ghép.
\\item Tính và so sánh diện tích toàn phần của hai hình tạo thành theo Cách 1 và Cách 2.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thể tích của mỗi hình lăng trụ đứng ban đầu là:\\\\
$V_0 = \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Cả hai cách ghép đều ghép khít hai khối giống hệt nhau nên thể tích hình tạo thành ở cả Cách 1 và Cách 2 đều bằng nhau và bằng:\\\\
$V = 2 V_0 = 2 \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\item \\textbf{Cách 1:} Hình hộp chữ nhật tạo thành có chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$.\\\\
Diện tích toàn phần theo Cách 1 là:\\\\
$S_{\\text{tp1}} = 2(%s \\cdot %s + %s \\cdot %s + %s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.\\\\
\\textbf{Cách 2:} Hình lăng trụ đứng tam giác cân tạo thành có đáy là tam giác cân với ba cạnh là $%s\\text{ cm}$, $%s\\text{ cm}$ và $2 \\cdot %s = %s\\text{ cm}$, đường cao đáy là $a = %s\\text{ cm}$.\\\\
Diện tích một mặt đáy là: $S_{\\text{đáy2}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích xung quanh là: $S_{\\text{xq2}} = (%s + %s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần theo Cách 2 là: $S_{\\text{tp2}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Vậy $S_{\\text{tp2}} > S_{\\text{tp1}}$ và lớn hơn là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}"""
        % (str(a), str(b), str(h), fmt_num(v_one),
           fmt_num(v_one), fmt_num(v_both),
           str(b), str(a), str(h),
           str(b), str(a), str(b), str(h), str(a), str(h), str(stp1),
           str(c), str(c), str(b), str(2 * b), str(a),
           str(2 * b), str(a), str(a * b),
           str(c), str(c), str(2 * b), str(h), str((2 * c + 2 * b) * h),
           str((2 * c + 2 * b) * h), str(a * b), str(stp2),
           str(stp2), str(stp1), str(hieu))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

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

def bt_dang18_p4_b2_c10_hh7(self):
    triples = [(6, 8, 10), (5, 12, 13), (9, 12, 15)]
    a, b, c = random.choice(triples)
    h = random.randint(3, 6)
    n_hop = random.choice([100, 200, 250, 500])
    gia_m2 = random.choice([15000, 20000, 25000])
    s_day = Fraction(a * b, 2)
    v = s_day * h
    sxq = (a + b + c) * h
    stp_1 = sxq + 2 * s_day
    tong_cm2 = n_hop * stp_1
    tong_m2 = Fraction(tong_cm2, 10000)
    tien = tong_m2 * gia_m2

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (2.8,0);\n"
        "\\coordinate (C) at (0,1.8);\n"
        "\\coordinate (A1) at (1.8,0.8);\n"
        "\\coordinate (B1) at (4.6,0.8);\n"
        "\\coordinate (C1) at (1.8,2.6);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (C)--(C1)--(B1)--(B);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(C1);\n"
        "\\node[left] at (0,0.9) {$%s\\text{ cm}$};\n"
        "\\node[below] at (1.4,0) {$%s\\text{ cm}$};\n"
        "\\node[above right] at (1.4,0.9) {$%s\\text{ cm}$};\n"
        "\\node[below right] at (3.7,0.4) {$%s\\text{ cm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (str(a), str(b), str(c), str(h))
    )

    noidungcauhoi = (
        """Một chiếc bánh ngọt có dạng hình lăng trụ đứng tam giác vuông với kích thước như hình vẽ: hai cạnh góc vuông của đáy là $%s\\text{ cm}$, $%s\\text{ cm}$, cạnh huyền là $%s\\text{ cm}$ và độ dày (chiều cao) của chiếc bánh là $%s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính thể tích của một chiếc bánh ngọt và diện tích vật liệu (bìa giấy) cần dùng để làm một chiếc hộp kín đựng vừa khít chiếc bánh đó (coi mép dán không đáng kể).
\\item Một tiệm bánh cần sản xuất $%s$ chiếc hộp đựng bánh như trên. Tính tổng diện tích bìa giấy cần dùng (theo đơn vị $\\text{m}^2$) và chi phí mua bìa biết giá $1\\text{ m}^2$ bìa là $%s\\text{ đồng}$.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h), tikz, str(n_hop), str(gia_m2))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Diện tích mặt đáy tam giác vuông của chiếc bánh là:\\\\
$S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của một chiếc bánh ngọt là:\\\\
$V = S_{\\text{đáy}} \\cdot %s = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Diện tích bìa giấy làm một chiếc hộp kín đựng vừa khít chiếc bánh chính là diện tích toàn phần của hình lăng trụ đứng:\\\\
$S_{\\text{xq}} = (%s + %s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
$S_{\\text{tp}} = S_{\\text{xq}} + 2 S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Tổng diện tích bìa giấy cần dùng cho $%s$ chiếc hộp là:\\\\
$S_{\\text{tổng}} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Đổi sang mét vuông ($1\\text{ m}^2 = 10\\,000\\text{ cm}^2$): $%s\\text{ cm}^2 = %s\\text{ m}^2$.\\\\
Chi phí mua bìa giấy là:\\\\
$%s \\cdot %s = %s\\text{ (đồng)}$.
\\end{enumEX}"""
        % (str(a), str(b), fmt_num(s_day),
           str(h), fmt_num(s_day), str(h), fmt_num(v),
           str(a), str(b), str(c), str(h), str(sxq),
           str(sxq), fmt_num(s_day), fmt_num(stp_1),
           str(n_hop), str(n_hop), fmt_num(stp_1), fmt_num(tong_cm2),
           fmt_num(tong_cm2), fmt_num(tong_m2),
           fmt_num(tong_m2), str(gia_m2), fmt_num(tien))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

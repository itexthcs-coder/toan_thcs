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

def bt_dang16_p4_b2_c10_hh7(self):
    # Đáy tam giác cân cạnh đáy a_day, hai mái nghiêng c_mai, đường cao h_leu, chiều dài lều L
    configs = [
        (Decimal("3.2"), Decimal("2"), Decimal("1.2"), 5, 45000),
        (Decimal("2.4"), Decimal("2"), Decimal("1.6"), 4, 50000),
        (Decimal("3.6"), Decimal("3"), Decimal("2.4"), 6, 40000),
    ]
    a_day, c_mai, h_leu, L, gia = random.choice(configs)
    s_day = (a_day * h_leu) / Decimal(2)
    v = s_day * Decimal(L)
    # Phủ bạt 4 phía trừ mặt tiếp đất => 2 mái + 2 tam giác đầu
    s_2mai = Decimal(2) * c_mai * Decimal(L)
    s_bat = s_2mai + Decimal(2) * s_day
    tien = s_bat * Decimal(gia)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (2.8,0);\n"
        "\\coordinate (C) at (1.4,1.6);\n"
        "\\coordinate (H) at (1.4,0);\n"
        "\\coordinate (A1) at (3.6,1.3);\n"
        "\\coordinate (B1) at (6.4,1.3);\n"
        "\\coordinate (C1) at (5.0,2.9);\n"
        "\\draw[line width=1pt] (A)--(B)--(B1)--(C1)--(C)--cycle (B)--(C) (C)--(C1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(C1) (C)--(H);\n"
        "\\node[below] at (1.4,0) {$%s\\text{ m}$};\n"
        "\\node[right] at (1.4,0.8) {$%s\\text{ m}$};\n"
        "\\node[above right] at (2.1,0.8) {$%s\\text{ m}$};\n"
        "\\node[below right] at (4.8,0.6) {$%s\\text{ m}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (fmt_num(a_day), fmt_num(h_leu), fmt_num(c_mai), str(L))
    )

    noidungcauhoi = (
        """Một nhóm học sinh dựng một chiếc lều trại dã ngoại dạng hình lăng trụ đứng tam giác cân với kích thước như hình vẽ: mặt đáy tam giác cân có cạnh tiếp đất $%s\\text{ m}$, chiều cao đỉnh lều $%s\\text{ m}$, độ dài mỗi mái nghiêng là $%s\\text{ m}$ và chiều dài lều là $%s\\text{ m}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính thể tích không gian bên trong chiếc lều.
\\item Biết lều được phủ vải bạt kín $4$ phía (gồm hai mái nghiêng và hai mặt tam giác ở hai đầu, không phủ phần tiếp đất). Tính diện tích vải bạt cần dùng và số tiền mua vải bạt biết giá $1\\text{ m}^2$ vải bạt là $%s\\text{ đồng}$.
\\end{enumEX}"""
        % (fmt_num(a_day), fmt_num(h_leu), fmt_num(c_mai), str(L), tikz, str(gia))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Diện tích mặt đáy tam giác của lều là:\\\\
$S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Thể tích không gian bên trong chiếc lều là:\\\\
$V = S_{\\text{đáy}} \\cdot %s = %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.
\\item Diện tích hai mái nghiêng hình chữ nhật của lều là:\\\\
$S_{\\text{2 mái}} = 2 \\cdot (%s \\cdot %s) = %s\\text{ (m}^2\\text{)}$.\\\\
Diện tích hai mặt tam giác ở hai đầu lều là: $2 S_{\\text{đáy}} = 2 \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Tổng diện tích vải bạt cần dùng để dựng lều là:\\\\
$S_{\\text{bạt}} = %s + %s = %s\\text{ (m}^2\\text{)}$.\\\\
Số tiền mua vải bạt phải trả là:\\\\
$%s \\cdot %s = %s\\text{ (đồng)}$.
\\end{enumEX}"""
        % (fmt_num(a_day), fmt_num(h_leu), fmt_num(s_day),
           str(L), fmt_num(s_day), str(L), fmt_num(v),
           fmt_num(c_mai), str(L), fmt_num(s_2mai),
           fmt_num(s_day), fmt_num(2 * s_day),
           fmt_num(s_2mai), fmt_num(2 * s_day), fmt_num(s_bat),
           fmt_num(s_bat), str(gia), fmt_num(tien))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

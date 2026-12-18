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

def bt_dang20_p4_b2_c10_hh7(self):
    # Đáy hình thang cân: đáy lớn a, đáy nhỏ b, cạnh bên c, đường cao hình thang h_thang, chiều dài L
    configs = [
        (36, 20, 10, 6, 50, 10, 25000),
        (30, 14, 10, 6, 60, 10, 20000),
        (40, 20, 15, 12, 50, 8, 30000),
    ]
    a, b, c, h_th, L, n_khuc, gia = random.choice(configs)
    s_day = Fraction((a + b) * h_th, 2)
    v_1_cm3 = s_day * L
    v_1_dm3 = Fraction(v_1_cm3, 1000)
    chu_vi = a + b + 2 * c
    sxq_1_cm2 = chu_vi * L
    tong_cm2 = n_khuc * sxq_1_cm2
    tong_m2 = Fraction(tong_cm2, 10000)
    tien = tong_m2 * gia

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (2.8,0);\n"
        "\\coordinate (C) at (2.1,1.1);\n"
        "\\coordinate (D) at (0.7,1.1);\n"
        "\\coordinate (B1) at (5.2,1.2);\n"
        "\\coordinate (C1) at (4.5,2.3);\n"
        "\\coordinate (D1) at (3.1,2.3);\n"
        "\\coordinate (A1) at (2.4,1.2);\n"
        "\\draw[line width=1pt] (A)--(B)--(B1)--(C1)--(D1)--(D)--cycle (B)--(C)--(D) (C)--(C1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(D1);\n"
        "\\node[below] at (1.4,0) {$%s\\text{ cm}$};\n"
        "\\node[above] at (1.4,1.1) {$%s\\text{ cm}$};\n"
        "\\node[left] at (0.35,0.6) {$%s\\text{ cm}$};\n"
        "\\node[below right] at (4.0,0.6) {$%s\\text{ cm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (str(a), str(b), str(c), str(L))
    )

    noidungcauhoi = (
        """Một khúc gỗ dùng để chặn bánh xe có dạng hình lăng trụ đứng tứ giác, đáy là hình thang cân có kích thước như hình vẽ: đáy lớn $%s\\text{ cm}$, đáy nhỏ $%s\\text{ cm}$, mỗi cạnh bên của hình thang là $%s\\text{ cm}$, chiều cao của hình thang là $%s\\text{ cm}$ và chiều dài khúc gỗ là $%s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính thể tích của một khúc gỗ theo đơn vị $\\text{cm}^3$ và $\\text{dm}^3$.
\\item Một bãi đỗ xe cần sơn xung quanh (không sơn hai mặt đáy hình thang cân) cho $%s$ khúc gỗ như trên. Tính tổng diện tích cần sơn (theo đơn vị $\\text{m}^2$) và chi phí sơn biết mỗi mét vuông sơn hết $%s\\text{ đồng}$.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h_th), str(L), tikz, str(n_khuc), str(gia))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Diện tích một mặt đáy hình thang cân của khúc gỗ là:\\\\
$S_{\\text{đáy}} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của một khúc gỗ là:\\\\
$V = S_{\\text{đáy}} \\cdot %s = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Đổi sang đề-xi-mét khối ($1\\text{ dm}^3 = 1\\,000\\text{ cm}^3$): $%s\\text{ cm}^3 = %s\\text{ dm}^3$.
\\item Chu vi một mặt đáy hình thang cân là:\\\\
$C = %s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh cần sơn của một khúc gỗ là:\\\\
$S_{\\text{xq}} = C \\cdot %s = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Tổng diện tích cần sơn cho $%s$ khúc gỗ là:\\\\
$S_{\\text{tổng}} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ (m}^2\\text{)}$.\\\\
Số tiền sơn phải trả là:\\\\
$%s \\cdot %s = %s\\text{ (đồng)}$.
\\end{enumEX}"""
        % (str(a), str(b), str(h_th), fmt_num(s_day),
           str(L), fmt_num(s_day), str(L), fmt_num(v_1_cm3),
           fmt_num(v_1_cm3), fmt_num(v_1_dm3),
           str(a), str(b), str(c), str(chu_vi),
           str(L), str(chu_vi), str(L), str(sxq_1_cm2),
           str(n_khuc), str(n_khuc), str(sxq_1_cm2), str(tong_cm2), fmt_num(tong_m2),
           fmt_num(tong_m2), str(gia), fmt_num(tien))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

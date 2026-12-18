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

def bt_dang19_p4_b1_c10_hh7(self):
    combos = [
        (50, 40, 30),
        (50, 30, 30),
        (60, 40, 30),
        (40, 30, 25)
    ]
    a, b, c = random.choice(combos)
    khung = 4 * (a + b + c)
    v_cm3 = a * b * c
    v_dm3 = v_cm3 / 1000.0
    sxq = 2 * (a + b) * c
    s_day = a * b
    s5_cm2 = sxq + s_day
    s5_m2 = s5_cm2 / 10000.0
    gia = random.choice([50, 80, 100])
    tien = s5_m2 * gia

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (5.4,1.1);\n'
        '\\coordinate (A) at (1.2,1.1);\n'
        '\\coordinate (B1) at (0,2.2);\n'
        '\\coordinate (C1) at (4.2,2.2);\n'
        '\\coordinate (D1) at (5.4,3.3);\n'
        '\\coordinate (A1) at (1.2,3.3);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\node[below] at (2.1,0) {$%s\\text{ cm}$};\n'
        '\\node[below right] at (4.8,0.55) {$%s\\text{ cm}$};\n'
        '\\node[right] at (5.4,2.2) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(b), str(c))

    noidungcauhoi = (
        '''Bạn Minh tự làm một chiếc hộp đựng đồ không nắp dạng hình hộp chữ nhật có khung bằng thép, bên ngoài bọc vải gồm $4$ mặt xung quanh và $1$ mặt đáy, với kích thước dài $%s\\text{ cm}$, rộng $%s\\text{ cm}$ và cao $%s\\text{ cm}$ (như hình vẽ, coi mép vải khâu nối không đáng kể).
%s
\\begin{enumEX}[a)]{1}
\\item Tính tổng chiều dài thanh thép cần dùng để làm đủ $12$ cạnh của khung hộp và tính thể tích của chiếc hộp theo đơn vị $\\text{dm}^3$.
\\item Tính diện tích vải bạn Minh cần dùng để bọc hộp (theo $\\text{cm}^2$ và $\\text{m}^2$), rồi tính tiền mua vải biết giá vải là $%s$ nghìn đồng$/\\text{m}^2$.
\\end{enumEX}'''
        % (str(a), str(b), str(c), tikz_code, str(gia))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Tổng chiều dài thanh thép để làm $12$ cạnh khung hộp là $4(%s + %s + %s) = %s\\text{ cm}$.\\\\
Thể tích của chiếc hộp là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3 = %s\\text{ dm}^3$.
\\item Diện tích xung quanh hộp là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích đáy hộp là $%s \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích vải cần dùng để bọc $5$ mặt là $%s + %s = %s\\text{ cm}^2 = %s\\text{ m}^2$.\\\\
Tiền mua vải là $%s \\cdot %s = %s$ (nghìn đồng).
\\end{enumEX}'''
        % (str(a), str(b), str(c), str(khung), str(a), str(b), str(c), str(v_cm3), fmt_num(v_dm3), str(a), str(b), str(c), str(sxq), str(a), str(b), str(s_day), str(sxq), str(s_day), str(s5_cm2), fmt_num(s5_m2), fmt_num(s5_m2), str(gia), fmt_num(tien))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        s = format((Decimal(val.numerator) / Decimal(val.denominator)).normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_essay(noidungcauhoi, loigiai):
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang17_p4_b3_c4_hh6(self):
    # Mỗi cánh cổng gồm khung HCN (d x r) và 2 hình thoi cạnh c ở trong
    combos = [
        (160, 60, 50, 85),
        (120, 80, 50, 90),
        (128, 48, 40, 75),
        (96, 36, 30, 80),
    ]
    d, r, c, gia = random.choice(combos)
    cv_hcn = 2 * (d + r)
    thep_thoi = 8 * c
    thep_1canh_cm = cv_hcn + thep_thoi
    thep_2canh_cm = 2 * thep_1canh_cm
    thep_m = Fraction(thep_2canh_cm, 100)
    tien = thep_m * gia * 1000
    s_1canh = d * r
    s_2thoi = 2 * (((d // 2) * r) // 2)
    s_ho_1canh = s_1canh - s_2thoi
    s_ho_2canh = 2 * s_ho_1canh

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.4,1.8);\n'
        '\\draw[line width=1pt] (0,0.9)--(1.1,1.8) node[midway, sloped, below] {$%s\\text{ cm}$} --(2.2,0.9)--(1.1,0)--cycle;\n'
        '\\draw[line width=1pt] (2.2,0.9)--(3.3,1.8)--(4.4,0.9)--(3.3,0)--cycle;\n'
        '\\node[above] at (2.2,1.8) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,0.9) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (c, d, r)
    )

    noidungcauhoi = (
        'Một bộ cổng sắt gồm $2$ cánh giống hệt nhau. Mỗi cánh là một khung thép hình chữ nhật dài $%s\\text{ cm}$, rộng $%s\\text{ cm}$, '
        'phía trong hàn ghép $2$ hình thoi bằng nhau có cạnh $%s\\text{ cm}$ chạm sát các mép khung (như hình vẽ một cánh cổng). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng độ dài thép (đổi ra $\\text{m}$) cần dùng để làm cả bộ cổng $2$ cánh đó (coi các mối hàn không đáng kể) và tính tiền thép biết giá $1\\text{ m}$ thép là $%s\\,000$ đồng.\n'
        '\\item Người thợ muốn ốp tôn kín toàn bộ phần diện tích còn hở ở xung quanh các hình thoi (bên trong khung chữ nhật nhưng nằm ngoài $2$ hình thoi) cho cả $2$ cánh cổng. Tính tổng diện tích tôn cần dùng (theo đơn vị $\\text{cm}^2$).\n'
        '\\end{enumEX}' % (d, r, c, tikz, gia)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với $1$ cánh cổng:\\\\\n'
        '- Chu vi khung chữ nhật ngoài là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        '- Độ dài thép làm $2$ hình thoi bên trong là: $2 \\cdot (4 \\cdot %s) = %s\\text{ (cm)}$.\\\\\n'
        '- Tổng độ dài thép làm $1$ cánh là: $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài thép làm cả $2$ cánh cổng là: $2 \\cdot %s = %s\\text{ (cm)} = %s\\text{ (m)}$.\\\\\n'
        'Chi phí tiền thép cho cả bộ cổng là: $%s \\cdot %s\\,000 = %s$ (đồng).\n'
        '\\item Trên $1$ cánh cổng, mỗi hình thoi có hai đường chéo dài $%s : 2 = %s\\text{ (cm)}$ và $%s\\text{ cm}$, nên tổng diện tích $2$ hình thoi là: $2 \\cdot \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích khung chữ nhật của $1$ cánh là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích phần cần ốp tôn ở $1$ cánh là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích tôn cần dùng cho cả $2$ cánh cổng là: $2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (d, r, cv_hcn, c, thep_thoi, cv_hcn, thep_thoi, thep_1canh_cm,
           thep_1canh_cm, thep_2canh_cm, fmt_num(thep_m), fmt_num(thep_m), gia, fmt_int(tien),
           d, d // 2, r, d // 2, r, s_2thoi, d, r, s_1canh, s_1canh, s_2thoi, s_ho_1canh, s_ho_1canh, s_ho_2canh)
    )
    return pack_essay(noidungcauhoi, loigiai)

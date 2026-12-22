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
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang19_p4_b2_c4_hh6(self):
    a = random.choice([30, 35, 40, 45])
    d1 = random.choice([40, 50, 60])
    d2 = random.choice([30, 36, 40])
    tong_tre = d1 + d2
    cv = 4 * a
    dt_cm2 = d1 * (d2 // 2)
    N = random.choice([10, 15, 20])
    gia_1_dieu = random.choice([35, 40, 45])
    tien = N * gia_1_dieu
    tong_dt_dm2 = fmt_num(Fraction(N * dt_cm2, 100))

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.8,0); \\coordinate (B) at (0,1.4);\n'
        '\\coordinate (C) at (1.8,0); \\coordinate (D) at (0,-1.4);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$}; \\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Để làm một chiếc diều hình thoi $ABCD$ có cạnh bằng $%s\\text{ cm}$, người thợ dùng hai thanh tre thẳng buộc vuông góc theo hai đường chéo $AC = %s\\text{ cm}$ và $BD = %s\\text{ cm}$ cắt nhau tại $O$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết vị trí giao điểm $O$ trên mỗi thanh tre và tính độ dài các đoạn $OA, OB$.\n'
        '\\item Tính tổng chiều dài dây viền quanh $4$ cạnh diều và tổng chiều dài hai thanh tre chéo của $1$ chiếc diều.\n'
        '\\item Tính diện tích giấy màu dùng để dán kín một mặt diều (theo đơn vị $\\text{cm}^2$). Nếu xưởng làm $%s$ chiếc diều như vậy với giá bán $%s\\,000$ đồng mỗi chiếc thì tổng diện tích giấy cần dùng (tính theo $\\text{dm}^2$) và tổng tiền thu được là bao nhiêu?\n'
        '\\end{enumEX}' % (a, d1, d2, tikz, N, gia_1_dieu)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong hình thoi $ABCD$, hai đường chéo $AC$ và $BD$ vuông góc với nhau và cắt nhau tại trung điểm $O$ của mỗi đường.\\\\\n'
        'Do đó $O$ là điểm chính giữa của mỗi thanh tre, và $OA = %s : 2 = %s\\text{ (cm)}$, $OB = %s : 2 = %s\\text{ (cm)}$.\n'
        '\\item Tổng chiều dài dây viền quanh $4$ cạnh diều là chu vi hình thoi: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chiều dài hai thanh tre làm hai đường chéo là: $%s + %s = %s\\text{ (cm)}$.\n'
        '\\item Theo cách ghép $4$ tam giác thành hình chữ nhật kích thước $AC \\times OB$, diện tích giấy dán một mặt diều là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích giấy cho $%s$ chiếc diều là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ dm}^2$.\\\\\n'
        'Tổng số tiền thu được khi bán $%s$ chiếc diều là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\n'
        '\\end{enumEX}' % (
            d1, d1 // 2, d2, d2 // 2,
            a, cv, d1, d2, tong_tre,
            d1, d2 // 2, dt_cm2,
            N, N, dt_cm2, N * dt_cm2, tong_dt_dm2,
            N, N, gia_1_dieu, tien
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

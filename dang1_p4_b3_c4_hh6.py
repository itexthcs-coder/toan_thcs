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

def bt_dang1_p4_b3_c4_hh6(self):
    d = randint(10, 20)
    r = randint(6, d - 2)
    m = randint(2, 6)
    n = randint(2, 6)
    while m == n:
        n = randint(2, 6)
    d_moi = d + m
    r_moi = r + n
    cv_cu = 2 * (d + r)
    s_cu = d * r
    cv_moi = 2 * (d_moi + r_moi)
    s_moi = d_moi * r_moi
    s1 = m * r
    s2 = d * n
    s3 = m * n
    s_tang = s_moi - s_cu

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (2.6,1.6);\n'
        '\\draw[line width=1pt, dashed] (2.6,0)--(3.5,0)--(3.5,2.3)--(0,2.3)--(0,1.6);\n'
        '\\draw[line width=1pt, dashed] (2.6,1.6)--(3.5,1.6) (2.6,1.6)--(2.6,2.3);\n'
        '\\node[below] at (1.3,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (3.05,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,0.8) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.95) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (d, m, r, n)
    )

    noidungcauhoi = (
        'Cho một hình chữ nhật ban đầu có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$. '
        'Nếu kéo dài chiều dài thêm $%s\\text{ cm}$ và kéo dài chiều rộng thêm $%s\\text{ cm}$ thì được một hình chữ nhật mới (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi và diện tích của hình chữ nhật ban đầu và hình chữ nhật mới.\n'
        '\\item Chia phần diện tích tăng thêm thành ba hình chữ nhật nhỏ (bằng các nét đứt như hình vẽ), hãy tính diện tích từng hình nhỏ đó và đối chiếu tổng của chúng với phần diện tích tăng thêm $S_{\\text{mới}} - S_{\\text{cũ}}$.\n'
        '\\end{enumEX}' % (d, r, m, n, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình chữ nhật ban đầu có chu vi là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$ và diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Hình chữ nhật mới có chiều dài $%s + %s = %s\\text{ (cm)}$ và chiều rộng $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi hình chữ nhật mới là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$ và diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Phần diện tích tăng thêm gồm ba hình chữ nhật nhỏ:\\\\\n'
        '- Hình chữ nhật bên phải có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, diện tích $S_1 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Hình chữ nhật phía trên có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, diện tích $S_2 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Hình chữ nhật ở góc trên bên phải có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, diện tích $S_3 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích ba phần là: $S_1 + S_2 + S_3 = %s + %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Hiệu diện tích hai hình lớn là: $S_{\\text{mới}} - S_{\\text{cũ}} = %s - %s = %s\\text{ (cm}^2\\text{)}$. Vậy hai kết quả hoàn toàn trùng khớp.\n'
        '\\end{enumEX}'
        % (d, r, cv_cu, d, r, s_cu, d, m, d_moi, r, n, r_moi, d_moi, r_moi, cv_moi, d_moi, r_moi, s_moi,
           m, r, m, r, s1, d, n, d, n, s2, m, n, m, n, s3, s1, s2, s3, s_tang, s_moi, s_cu, s_tang)
    )
    return pack_essay(noidungcauhoi, loigiai)

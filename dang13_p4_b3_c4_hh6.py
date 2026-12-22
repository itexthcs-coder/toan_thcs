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

def bt_dang13_p4_b3_c4_hh6(self):
    a = randint(16, 26)
    b = randint(10, a - 2)
    d1 = random.choice([2, 3, 4])
    d2 = random.choice([1, 2, 3])
    while d1 == d2:
        d2 = random.choice([1, 2, 3])
    a_con = a - d1
    b_con = b - d2
    s_con = a_con * b_con
    s_lon = a * b
    s_thap = s_lon - s_con

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.8,2.2);\n'
        '\\draw[line width=1pt] (0,1.15)--(1.2,1.15)--(1.2,0) (1.6,0)--(1.6,1.15)--(3.8,1.15) (3.8,1.4)--(1.6,1.4)--(1.6,2.2) (1.2,2.2)--(1.2,1.4)--(0,1.4);\n'
        '\\node[below] at (1.9,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.1) {$%s\\text{ cm}$};\n'
        '\\node[above] at (1.4,2.2) {$%s\\text{ cm}$};\n'
        '\\node[right] at (3.8,1.275) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, d1, d2)
    )

    noidungcauhoi = (
        'Cho một hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ bị chia bởi hai dải đường thẳng góc vuông góc nhau: dải dọc rộng $%s\\text{ cm}$ và dải ngang rộng $%s\\text{ cm}$ (vị trí lệch tâm như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao dù dịch chuyển hai dải chữ thập này sang các vị trí khác nhau (nhưng vẫn song song với các cạnh và nằm bên trong hình chữ nhật), tổng diện tích $4$ hình chữ nhật nhỏ ở bốn góc vẫn không thay đổi.\n'
        '\\item Tính tổng diện tích $4$ hình chữ nhật nhỏ ở bốn góc và diện tích phần chữ thập của hai dải đường.\n'
        '\\end{enumEX}' % (a, b, d1, d2, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nếu tịnh tiến $4$ hình chữ nhật nhỏ ở bốn góc sát lại gần nhau theo chiều ngang một khoảng $%s\\text{ cm}$ và theo chiều dọc một khoảng $%s\\text{ cm}$, ta luôn ghép khít được thành một hình chữ nhật có chiều dài $%s - %s = %s\\text{ (cm)}$ và chiều rộng $%s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Kích thước này chỉ phụ thuộc vào kích thước hình lớn và bề rộng hai dải chữ thập, hoàn toàn không phụ thuộc vị trí đặt hai dải.\n'
        '\\item Tổng diện tích $4$ hình chữ nhật nhỏ còn lại là: $S_{\\text{còn}} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình chữ nhật lớn ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích phần chữ thập tạo bởi hai dải đường là: $S_{\\text{thập}} = %s - %s = %s\\text{ (cm}^2\\text{)}$ (hoặc $%s \\cdot %s + %s \\cdot %s - %s \\cdot %s = %s\\text{ cm}^2$).\n'
        '\\end{enumEX}'
        % (d1, d2, a, d1, a_con, b, d2, b_con, a_con, b_con, s_con, a, b, s_lon, s_lon, s_con, s_thap,
           d1, b, d2, a, d1, d2, s_thap)
    )
    return pack_essay(noidungcauhoi, loigiai)

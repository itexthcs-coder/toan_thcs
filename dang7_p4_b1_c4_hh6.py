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

def bt_dang7_p4_b1_c4_hh6(self):
    a = random.randint(2, 10)
    b = 2 * a
    c = 3 * a
    dt_tong = a * a + b * b + c * c
    cv_ngoai = 12 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(6,0)--(6,3)--(3,3)--(3,2)--(1,2)--(1,1)--(0,1)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1,0)--(1,1) (3,0)--(3,2);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Đặt sát nhau trên cùng một đường thẳng nằm ngang ba hình vuông theo thứ tự kích thước tăng dần có cạnh lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$ và $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi và diện tích của mỗi hình vuông ban đầu (lập bảng thống kê).\n'
        '\\item Tính tổng diện tích của cả hình ghép tạo thành.\n'
        '\\item Tính chu vi đường viền bên ngoài cùng (phần nét liền) của hình ghép.\n'
        '\\end{enumEX}' % (a, b, c, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê chu vi và diện tích của từng hình vuông:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Hình vuông & Độ dài cạnh & Chu vi & Diện tích \\\\\n'
        '\\hline\n'
        'Thứ nhất & $%s\\text{ cm}$ & $4 \\cdot %s = %s\\text{ cm}$ & $%s \\cdot %s = %s\\text{ cm}^2$ \\\\\n'
        '\\hline\n'
        'Thứ hai & $%s\\text{ cm}$ & $4 \\cdot %s = %s\\text{ cm}$ & $%s \\cdot %s = %s\\text{ cm}^2$ \\\\\n'
        '\\hline\n'
        'Thứ ba & $%s\\text{ cm}$ & $4 \\cdot %s = %s\\text{ cm}$ & $%s \\cdot %s = %s\\text{ cm}^2$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tổng diện tích của hình ghép là: $%s + %s + %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Đếm độ dài các đoạn trên đường viền nét liền bên ngoài theo chiều kim đồng hồ bắt đầu từ góc dưới trái:\\\\\n'
        '- Cạnh đáy dưới: $%s + %s + %s = %s\\text{ (cm)}$.\\\\\n'
        '- Cạnh phải hình vuông lớn: $%s\\text{ cm}$.\\\\\n'
        '- Cạnh trên hình vuông lớn: $%s\\text{ cm}$.\\\\\n'
        '- Đoạn bậc xuống từ hình vuông thứ ba sang thứ hai: $%s - %s = %s\\text{ (cm)}$.\\\\\n'
        '- Cạnh trên hình vuông thứ hai: $%s\\text{ cm}$.\\\\\n'
        '- Đoạn bậc xuống từ hình vuông thứ hai sang thứ nhất: $%s - %s = %s\\text{ (cm)}$.\\\\\n'
        '- Cạnh trên và cạnh trái hình vuông thứ nhất: $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Vậy chu vi đường viền ngoài cùng là: $%s + %s + %s + %s + %s + %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (
            a, a, 4 * a, a, a, a * a,
            b, b, 4 * b, b, b, b * b,
            c, c, 4 * c, c, c, c * c,
            a * a, b * b, c * c, dt_tong,
            a, b, c, a + b + c,
            c, c,
            c, b, c - b,
            b,
            b, a, b - a,
            a, a, 2 * a,
            a + b + c, c, c, c - b, b, b - a, 2 * a, cv_ngoai
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

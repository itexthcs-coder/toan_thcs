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

def bt_dang10_p4_b3_c6_ds6(self):
    # Dạng 10: Hoàn thiện sơ đồ tháp cộng 3 tầng và kiểm tra quy luật bằng hai cách (TikZ)
    while True:
        b = random.choice([12, 15, 18, 20, 25])
        x1 = random.choice([i for i in range(-5, 6) if i != 0])
        x2 = random.choice([i for i in range(-7, 8) if i != 0 and i != -x1])
        x3 = random.choice([i for i in range(-6, 9) if i != 0 and i != -x2])
        y1 = x1 + x2
        y2 = x2 + x3
        z1 = y1 + y2
        if y1 != 0 and y2 != 0 and z1 != 0 and abs(z1) < 25 and math.gcd(abs(x1), b) == 1 and math.gcd(abs(x2), b) == 1 and math.gcd(abs(y2), b) == 1:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.88, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0)--(2.4,3.4)--(4.8,0);\n'
        '\\draw[line width=1pt] (1.2,1.7)--(2.4,0)--(3.6,1.7);\n'
        '\\foreach \\px/\\py in {2.4/3.4, 1.2/1.7, 3.6/1.7, 0/0, 2.4/0, 4.8/0}{\n'
        '  \\fill[white] (\\px,\\py) circle (0.58cm);\n'
        '  \\draw[line width=1pt] (\\px,\\py) circle (0.58cm);\n'
        '}\n'
        '\\node at (2.4,3.4) {$C$};\n'
        '\\node at (1.2,1.7) {$B$};\n'
        '\\node at (3.6,1.7) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (0,0) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (2.4,0) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (4.8,0) {$A$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (y2, b, x1, b, x2, b)
    )

    fA = Fraction(x3, b)
    fB = Fraction(y1, b)
    fC = Fraction(z1, b)
    sA = '\\dfrac{%s}{%s}' % (fA.numerator, fA.denominator) if fA.denominator > 1 else str(fA.numerator)
    sB = '\\dfrac{%s}{%s}' % (fB.numerator, fB.denominator) if fB.denominator > 1 else str(fB.numerator)
    sC = '\\dfrac{%s}{%s}' % (fC.numerator, fC.denominator) if fC.denominator > 1 else str(fC.numerator)

    noidungcauhoi = ('''Trong sơ đồ hình tháp sau, số trong mỗi ô ở hàng trên bằng tổng của hai số trong hai ô kề nó ở hàng dưới:
%s
\\begin{enumEX}[a)]{1}
\\item Tìm các phân số thích hợp thay thế cho các chữ cái $A, B, C$ (rút gọn tối giản nếu được).
\\item Kiểm tra lại giá trị ở ô đỉnh $C$ bằng công thức liên hệ trực tiếp với ba số ở hàng dưới cùng: $\\dfrac{%s}{%s} + 2 \\cdot \\dfrac{%s}{%s} + A$.
\\end{enumEX}''' % (tikz, x1, b, x2, b))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính lần lượt từng ô:\\\\
- Ô $B$ là tổng hai ô kề bên dưới: $B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn bằng $%s$).\\\\
- Ta có $\\dfrac{%s}{%s} + A = \\dfrac{%s}{%s} \\Rightarrow A = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn bằng $%s$).\\\\
- Ô đỉnh $C = B + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn bằng $%s$).
\\item Kiểm tra theo hàng đáy:\\\\
$\\dfrac{%s}{%s} + 2 \\cdot \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s + 2 \\cdot (%s) + (%s)}{%s} = \\dfrac{%s}{%s} = %s = C$.
\\end{enumEX}''' % (
        x1, b, x2, b, y1, b, sB,
        x2, b, y2, b, y2, b, x2, b, x3, b, sA,
        y2, b, y1, b, y2, b, z1, b, sC,
        x1, b, x2, b, x3, b, x1, x2, x3, b, z1, b, sC
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

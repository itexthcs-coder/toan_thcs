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

def bt_dang16_p4_b1_c6_ds6(self):
    # Dạng 16: Bài toán thực tế hai vòi nước chảy vào hai bể, so sánh bằng phân số bằng nhau (TikZ)
    p, q = random.choice([(1, 4), (1, 3), (2, 5), (3, 4), (3, 5)])
    k1 = random.choice([8, 10, 12])
    k2 = random.choice([15, 16, 18])
    t1, T1 = p * k1, q * k1
    t2, T2 = p * k2, q * k2
    V1 = random.choice([120, 180, 240, 300])
    V2 = random.choice([150, 200, 360])
    lit1 = (V1 * p) // q
    lit2 = (V2 * p) // q

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\begin{scope}[shift={(-2.6,0)}]\n'
        '\\fill[black!15] (0,0) rectangle (3.0,0.9);\n'
        '\\draw[line width=1pt] (0,2.0)--(0,0)--(3.0,0)--(3.0,2.0);\n'
        '\\draw[line width=0.8pt, dashed] (0,0.9)--(3.0,0.9);\n'
        '\\node at (1.5,0.45) {Đã chảy};\n'
        '\\node at (1.5,-0.4) {Bể $1$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(2.6,0)}]\n'
        '\\fill[black!15] (0,0) rectangle (3.0,0.9);\n'
        '\\draw[line width=1pt] (0,2.0)--(0,0)--(3.0,0)--(3.0,2.0);\n'
        '\\draw[line width=0.8pt, dashed] (0,0.9)--(3.0,0.9);\n'
        '\\node at (1.5,0.45) {Đã chảy};\n'
        '\\node at (1.5,-0.4) {Bể $2$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Vòi thứ nhất chảy đầy một bể $1$ không có nước có dung tích $%s$ lít sau $%s$ phút; vòi thứ hai chảy đầy một bể $2$ không có nước có dung tích $%s$ lít sau $%s$ phút. Người ta mở vòi thứ nhất chảy trong $%s$ phút và mở vòi thứ hai chảy trong $%s$ phút rồi cùng khóa lại (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biểu thị lượng nước đã chảy so với toàn bộ bể ở mỗi bể dưới dạng phân số tối giản và giải thích vì sao phần bể có nước ở hai bể là bằng nhau.\n'
        '\\item Tính số lít nước đã chảy được vào mỗi bể và số lít nước còn thiếu ở mỗi bể.\n'
        '\\end{enumEX}'
        % (V1, T1, V2, T2, t1, t2, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Ở Bể $1$: sau $%s$ phút lượng nước đã chảy chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể (chia tử và mẫu cho $%s$).\\\\\n'
        '- Ở Bể $2$: sau $%s$ phút lượng nước đã chảy chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể (chia tử và mẫu cho $%s$).\\\\\n'
        'Vì cả hai phân số đều rút gọn về cùng phân số tối giản $\\dfrac{%s}{%s}$ (hoặc kiểm tra $%s \\cdot %s = %s \\cdot %s = %s$) nên phần bể đã có nước ở hai bể là bằng nhau.\n'
        '\\item - Lượng nước đã chảy vào Bể $1$ là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (lít); còn thiếu: $%s - %s = %s$ (lít).\\\\\n'
        '- Lượng nước đã chảy vào Bể $2$ là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (lít); còn thiếu: $%s - %s = %s$ (lít).\n'
        '\\end{enumEX}'
        % (t1, t1, T1, p, q, k1, t2, t2, T2, p, q, k2, p, q, t1, T2, T1, t2, t1 * T2, p, q, V1, lit1, V1, lit1, V1 - lit1, p, q, V2, lit2, V2, lit2, V2 - lit2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

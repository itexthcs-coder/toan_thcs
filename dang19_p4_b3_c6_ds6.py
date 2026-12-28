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

def bt_dang19_p4_b3_c6_ds6(self):
    # Dạng 19: Bài toán hai vòi chảy vào và vòi xả nước trong bể (TikZ)
    while True:
        t1, t2, t3 = random.sample([3, 4, 5, 6, 8, 10, 12], 3)
        if math.lcm(t1, t2, t3) > 40:
            continue
        f1 = Fraction(1, t1)
        f2 = Fraction(1, t2)
        f3 = Fraction(1, t3)
        f_in = f1 + f2
        f_net = f_in - f3
        f_empty = Fraction(1, 1) - f_net
        if f_net > Fraction(1, 4) and f_empty > 0 and f_in.denominator > 1 and f_net.denominator > 1 and f_empty.denominator > 1:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!14] (0,0) rectangle (4.0,0.9);\n'
        '\\draw[line width=1.1pt] (0,2.2)--(0,0)--(4.0,0)--(4.0,2.2);\n'
        '\\draw[line width=0.8pt, dashed] (0,0.9)--(4.0,0.9);\n'
        '\\draw[line width=1pt] (0.2,2.7)--(0.8,2.7)--(0.8,2.35);\n'
        '\\node[above] at (0.5,2.72) {Vòi 1};\n'
        '\\draw[line width=1pt] (3.8,2.7)--(3.2,2.7)--(3.2,2.35);\n'
        '\\node[above] at (3.5,2.72) {Vòi 2};\n'
        '\\draw[line width=1pt] (4.0,0.3)--(4.6,0.3)--(4.6,0.0);\n'
        '\\node[right] at (4.65,0.25) {Vòi xả};\n'
        '\\node at (2.0,0.45) {Nước trong bể};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('''Một bể chứa nước hiện đang cạn. Nếu mở riêng từng vòi thì Vòi $1$ chảy đầy bể trong $%s$ giờ, Vòi $2$ chảy đầy bể trong $%s$ giờ, còn Vòi xả mở khi bể đầy sẽ rút cạn hết nước trong $%s$ giờ (như hình vẽ):
%s
\\begin{enumEX}[a)]{1}
\\item Trong $1$ giờ, nếu mở đồng thời cả Vòi $1$ và Vòi $2$ (đóng Vòi xả) thì lượng nước chảy được chiếm bao nhiêu phần bể?
\\item Nếu mở đồng thời cả ba vòi (Vòi $1$, Vòi $2$ và Vòi xả) trong $1$ giờ thì lượng nước thực tế có trong bể là bao nhiêu phần bể, và phần bể còn trống chiếm bao nhiêu phần bể?
\\end{enumEX}''' % (t1, t2, t3, tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Trong $1$ giờ, Vòi $1$ chảy được $\\dfrac{1}{%s}$ bể và Vòi $2$ chảy được $\\dfrac{1}{%s}$ bể.\\\\
Khi mở cả Vòi $1$ và Vòi $2$ trong $1$ giờ thì lượng nước chảy được chiếm:\\\\
$\\dfrac{1}{%s} + \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ (bể).
\\item Trong $1$ giờ, Vòi xả rút bớt đi $\\dfrac{1}{%s}$ bể.\\\\
Khi mở cả ba vòi trong $1$ giờ, lượng nước thực tế có trong bể là:\\\\
$\\dfrac{%s}{%s} - \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ (bể).\\\\
Phần bể còn trống chiếm: $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (bể).
\\end{enumEX}''' % (
        t1, t2, t1, t2, f_in.numerator, f_in.denominator,
        t3, f_in.numerator, f_in.denominator, t3, f_net.numerator, f_net.denominator,
        f_net.numerator, f_net.denominator, f_empty.numerator, f_empty.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

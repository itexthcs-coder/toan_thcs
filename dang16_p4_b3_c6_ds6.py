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

def bt_dang16_p4_b3_c6_ds6(self):
    # Dạng 16: Bài toán thực tế thời gian hoàn thành công việc theo 3 buổi và quy đổi phút (TikZ)
    while True:
        T = random.choice([3, 4, 5])
        b1, b2 = random.sample([3, 4, 5, 6], 2)
        a1 = random.choice([i for i in range(1, 2 * b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, 2 * b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(a1, b1)
        f2 = Fraction(a2, b2)
        f_done = f1 + f2
        f_rem = Fraction(T, 1) - f_done
        if Fraction(1, 2) < f_rem < Fraction(3, 2) and f_rem.denominator > 1 and (f_rem * 60).denominator == 1:
            break

    mins_rem = (f_rem * 60).numerator
    mc = math.lcm(b1, b2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.2pt] (0,0)--(10.2,0);\n'
        '\\draw[line width=1pt] (0,-0.15)--(0,0.15) (3.4,-0.15)--(3.4,0.15) (6.8,-0.15)--(6.8,0.15) (10.2,-0.15)--(10.2,0.15);\n'
        '\\node[above] at (1.7,0.12) {Sáng: $\\dfrac{%s}{%s}$ giờ};\n'
        '\\node[above] at (5.1,0.12) {Chiều: $\\dfrac{%s}{%s}$ giờ};\n'
        '\\node[above] at (8.5,0.12) {Tối: ? giờ};\n'
        '\\draw[<->, thin] (0,-0.45)--(10.2,-0.45) node[midway, below] {Tổng thời gian dự kiến: $%s$ giờ};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a1, b1, a2, b2, T)
    )

    noidungcauhoi = ('''Bạn Tuấn dự kiến cần $%s$ giờ ngày Chủ nhật để hoàn thành mô hình lắp ghép. Buổi sáng bạn làm trong $\\dfrac{%s}{%s}$ giờ, buổi chiều bạn tiếp tục làm trong $\\dfrac{%s}{%s}$ giờ (như sơ đồ minh họa):
%s
\\begin{enumEX}[a)]{1}
\\item Hỏi tổng cộng cả buổi sáng và buổi chiều bạn Tuấn đã dành bao nhiêu giờ cho mô hình?
\\item Để hoàn thành đúng kế hoạch, buổi tối bạn Tuấn cần làm thêm bao nhiêu giờ nữa (tính dưới dạng phân số tối giản và đổi ra phút)?
\\end{enumEX}''' % (T, a1, b1, a2, b2, tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tổng thời gian bạn Tuấn đã làm trong hai buổi sáng và chiều là:\\\\
$\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (giờ) (quy đồng với mẫu chung $%s$).
\\item Thời gian buổi tối bạn Tuấn cần làm thêm để hoàn thành mô hình là:\\\\
$%s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (giờ).\\\\
Đổi sang phút ($1$ giờ $= 60$ phút): $\\dfrac{%s}{%s} \\cdot 60 = %s$ (phút).
\\end{enumEX}''' % (
        a1, b1, a2, b2, f_done.numerator, f_done.denominator, mc,
        T, f_done.numerator, f_done.denominator, f_rem.numerator, f_rem.denominator,
        f_rem.numerator, f_rem.denominator, mins_rem
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

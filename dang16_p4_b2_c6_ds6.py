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

def bt_dang16_p4_b2_c6_ds6(self):
    # Dạng 16: Bài toán thực tế so sánh tỉ lệ diện tích rừng trồng của hai tỉnh (TikZ)
    while True:
        S_A = random.choice([120, 140, 150, 180, 200])
        S_B = random.choice([90, 100, 120, 160, 180])
        if S_A == S_B:
            continue
        nat_A = random.randint(S_A // 2 + 10, S_A - 20)
        nat_B = random.randint(S_B // 2 + 10, S_B - 15)
        pl_A = S_A - nat_A
        pl_B = S_B - nat_B
        fA = Fraction(pl_A, S_A)
        fB = Fraction(pl_B, S_B)
        if fA != fB and fA.denominator <= 20 and fB.denominator <= 20:
            break

    mc = math.lcm(fA.denominator, fB.denominator)
    nA = fA.numerator * (mc // fA.denominator)
    nB = fB.numerator * (mc // fB.denominator)
    sym = '>' if fA > fB else '<'
    winner = 'Tỉnh A' if fA > fB else 'Tỉnh B'

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!20] (0,1.2) rectangle (4.0,1.8);\n'
        '\\draw[line width=1pt] (0,1.2) rectangle (7.4,1.8);\n'
        '\\node[left] at (-0.2,1.5) {Tỉnh $A$};\n'
        '\\node at (2.0,1.5) {Rừng tự nhiên: $%s$};\n'
        '\\node at (5.7,1.5) {Rừng trồng: $%s$};\n'
        '\\fill[black!20] (0,0.0) rectangle (4.0,0.6);\n'
        '\\draw[line width=1pt] (0,0.0) rectangle (7.4,0.6);\n'
        '\\node[left] at (-0.2,0.3) {Tỉnh $B$};\n'
        '\\node at (2.0,0.3) {Rừng tự nhiên: $%s$};\n'
        '\\node at (5.7,0.3) {Rừng trồng: $%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (nat_A, pl_A, nat_B, pl_B)
    )

    noidungcauhoi = ('''Thống kê diện tích đất có rừng (đơn vị: nghìn héc-ta) của hai tỉnh $A$ và $B$ được minh họa theo sơ đồ sau (Tỉnh $A$ có tổng diện tích $%s$ nghìn héc-ta, Tỉnh $B$ có tổng diện tích $%s$ nghìn héc-ta):
%s
\\begin{enumEX}[a)]{1}
\\item Tính diện tích rừng trồng ở mỗi tỉnh và viết các phân số tối giản biểu thị phần diện tích rừng trồng so với tổng diện tích đất có rừng của từng tỉnh.
\\item Quy đồng mẫu số hai phân số vừa tìm được để cho biết tỉnh nào có tỉ lệ diện tích rừng trồng cao hơn.
\\end{enumEX}''' % (S_A, S_B, tikz))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Diện tích rừng trồng của Tỉnh $A$ là: $%s - %s = %s$ (nghìn héc-ta).\\\\
Phân số tối giản biểu thị tỉ lệ rừng trồng của Tỉnh $A$ là: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Diện tích rừng trồng của Tỉnh $B$ là: $%s - %s = %s$ (nghìn héc-ta).\\\\
Phân số tối giản biểu thị tỉ lệ rừng trồng của Tỉnh $B$ là: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item Mẫu số chung nhỏ nhất của hai phân số là $\\text{BCNN}(%s, %s) = %s$.\\\\
Quy đồng mẫu chung $%s$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.\\\\
Vậy %s có tỉ lệ diện tích rừng trồng cao hơn.
\\end{enumEX}''' % (
        S_A, nat_A, pl_A,
        pl_A, S_A, fA.numerator, fA.denominator,
        S_B, nat_B, pl_B,
        pl_B, S_B, fB.numerator, fB.denominator,
        fA.denominator, fB.denominator, mc, mc,
        fA.numerator, fA.denominator, nA, mc,
        fB.numerator, fB.denominator, nB, mc,
        nA, sym, nB, fA.numerator, fA.denominator, sym, fB.numerator, fB.denominator, winner
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

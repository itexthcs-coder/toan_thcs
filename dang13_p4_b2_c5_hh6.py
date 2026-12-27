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

def bt_dang13_p4_b2_c5_hh6(self):
    # Dạng 13: Gấp giấy chữ nhật 2 lần vuông góc cắt bỏ phần ở tâm O tạo khung hình chữ nhật rỗng giữa (TikZ)
    a = random.choice([8, 10, 12])
    b = random.choice([5, 6, 7])
    u = random.choice([3, 4])
    v = random.choice([2, 3])
    while u >= a - 1:
        u = 3
    while v >= b - 1:
        v = 2

    L = 2 * a
    W = 2 * b
    lu = 2 * u
    wv = 2 * v
    s_rem = L * W - lu * wv
    cv_out = 2 * (L + W)
    cv_in = 2 * (lu + wv)
    cv_tot = cv_out + cv_in

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(3.6,0)--(3.6,2.4)--(0,2.4)--cycle;\n'
        '\\fill[black!18] (0,0)--(1.6,0)--(1.6,1.1)--(0,1.1)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1.6,0)--(1.6,1.1)--(0,1.1);\n'
        '\\draw[line width=1.4pt] (0,0)--(0,2.4);\n'
        '\\draw[line width=1.4pt] (0,0)--(3.6,0);\n'
        '\\fill (0,0) circle (1.4pt) node[below left] {$O$};\n'
        '\\node at (0.8,0.55) {Cắt bỏ};\n'
        '\\draw[<->, thin] (0,2.65)--(3.6,2.65) node[midway, above] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (3.85,0)--(3.85,2.4) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (0,-0.35)--(1.6,-0.35) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (1.85,0)--(1.85,1.1) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, b, u, v)
    )

    noidungcauhoi = (
        'Từ một tờ giấy hình chữ nhật, bạn Hà gấp đôi hai lần liên tiếp theo hai đường thẳng vuông góc cắt nhau tại tâm đối xứng $O$ của tờ giấy để được một hình chữ nhật nhỏ kích thước $%s\\text{ cm} \\times %s\\text{ cm}$. Tại góc chứa điểm $O$ (nơi hai nếp gấp cắt nhau), bạn cắt bỏ phần hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ (phần tô màu trong hình vẽ) rồi mở hết giấy ra. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mô tả hình dạng phần giấy thu được khi mở hết ra, cho biết kích thước phần trống ở giữa, tâm đối xứng và số trục đối xứng của hình.\n'
        '\\item Tính diện tích phần giấy còn lại và tổng chu vi đường viền ngoài cùng viền lỗ bên trong của phần giấy đó.\n'
        '\\end{enumEX}'
        % (a, b, u, v, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi mở tờ giấy gấp $4$ lớp ra theo hai nếp gấp vuông góc tại $O$, phần cắt bỏ ở chính giữa $4$ lớp ghép thành một lỗ hình chữ nhật kích thước $(2 \\cdot %s)\\text{ cm} \\times (2 \\cdot %s)\\text{ cm} = %s\\text{ cm} \\times %s\\text{ cm}$ có tâm tại $O$.\\\\\n'
        'Phần giấy còn lại là một khung hình chữ nhật rỗng ở giữa, nhận giao điểm $O$ của hai nếp gấp làm tâm đối xứng và có $2$ trục đối xứng là hai đường nếp gấp vuông góc.\n'
        '\\item Kích thước tờ giấy ban đầu là $(2 \\cdot %s)\\text{ cm} \\times (2 \\cdot %s)\\text{ cm} = %s\\text{ cm} \\times %s\\text{ cm}$.\\\\\n'
        'Diện tích tờ giấy ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích phần lỗ cắt bỏ ở giữa là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$ (bằng $4 \\cdot %s \\cdot %s$).\\\\\n'
        'Diện tích phần khung giấy còn lại là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Chu vi đường viền ngoài là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi viền lỗ hình chữ nhật bên trong là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi cả hai đường viền là: $%s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
        % (u, v, lu, wv, a, b, L, W, L, W, L * W, lu, wv, lu * wv, u, v, L * W, lu * wv, s_rem, L, W, cv_out, lu, wv, cv_in, cv_out, cv_in, cv_tot)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

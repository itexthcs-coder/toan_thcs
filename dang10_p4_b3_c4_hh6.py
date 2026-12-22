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

def bt_dang10_p4_b3_c4_hh6(self):
    k = random.choice([2, 3, 4])
    x_val = randint(3, 7)
    mc = k * x_val
    bc = x_val + mc
    ab = randint(6, 12)
    s_hcn = ab * bc
    s_hbh = mc * ab
    s_2tg = x_val * ab

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (D) at (4.0,0);\n'
        '\\coordinate (C) at (4.0,2.0); \\coordinate (B) at (0,2.0);\n'
        '\\coordinate (M) at (1.3,2.0); \\coordinate (N) at (2.7,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M) (C)--(N);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$}; \\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Trên cạnh $BC$ lấy điểm $M$ và trên cạnh $AD$ lấy điểm $N$ sao cho $BM = DN = x\\text{ (cm)}$ ($0 < x < %s$) để tạo thành hình bình hành $AMCN$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với $x = %s\\text{ cm}$, tính diện tích hình bình hành $AMCN$ và tổng diện tích hai tam giác vuông $ABM, CDN$.\n'
        '\\item Tìm giá trị của $x$ để diện tích hình bình hành $AMCN$ gấp $%s$ lần tổng diện tích hai tam giác $ABM$ và $CDN$.\n'
        '\\end{enumEX}' % (ab, bc, bc, tikz, x_val + 1 if x_val + 1 < bc else x_val - 1, k)
    )
    x_a = x_val + 1 if x_val + 1 < bc else x_val - 1
    mc_a = bc - x_a
    s_hbh_a = mc_a * ab
    s_2tg_a = x_a * ab
    part_sum = k + 1

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với $x = %s\\text{ cm}$: Ta có $MC = BC - BM = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình bình hành $AMCN$ là: $S_{AMCN} = MC \\cdot AB = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình chữ nhật $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích hai tam giác $ABM$ và $CDN$ là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Để diện tích hình bình hành $AMCN$ gấp $%s$ lần tổng diện tích hai tam giác $ABM, CDN$ thì diện tích hình bình hành $AMCN$ chiếm $\\dfrac{%s}{%s}$ diện tích hình chữ nhật $ABCD$, còn tổng diện tích hai tam giác chiếm $\\dfrac{1}{%s}$ diện tích hình chữ nhật $ABCD$.\\\\\n'
        'Vì chiều cao $AB$ không đổi nên tổng diện tích hai tam giác bằng $\\dfrac{1}{%s}$ diện tích $ABCD$ khi và chỉ khi $BM = \\dfrac{1}{%s} BC$.\\\\\n'
        'Vậy $x = %s : %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (x_a, bc, x_a, mc_a, mc_a, ab, s_hbh_a, ab, bc, s_hcn, s_hcn, s_hbh_a, s_2tg_a,
           k, k, part_sum, part_sum, part_sum, part_sum, bc, part_sum, x_val)
    )
    return pack_essay(noidungcauhoi, loigiai)

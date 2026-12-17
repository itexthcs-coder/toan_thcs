# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang17_p4_b4_c9_hh7(self):
    r_val = random.randint(15, 35)
    half_p = random.randint(6 * r_val + 10, 6 * r_val + 30)
    P = 2 * half_p
    S = half_p * r_val
    tot_path = 3 * r_val

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2.2,4);\n'
        '\\coordinate (I) at (2.43,1.35);\n'
        '\\coordinate (H) at (2.43,0);\n'
        '\\coordinate (K) at (3.44,2.69);\n'
        '\\coordinate (L) at (1.24,2.25);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (I)--(H) (I)--(K) (I)--(L);\n'
        '\\draw[line width=0.8pt] (H) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above right] {$I$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[above right] {$K$};\n'
        '\\fill (L) circle (1pt) node[above left] {$L$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Ba tuyến đường thẳng cắt nhau tạo thành một khu dân cư hình tam giác $ABC$. Chính quyền dự kiến xây dựng một trạm y tế tại vị trí $I$ bên trong tam giác sao cho khoảng cách từ $I$ đến cả ba tuyến đường đều bằng nhau, đồng thời làm ba lối đi thẳng vuông góc từ $I$ tới ba tuyến đường tại $H, K, L$ ($H \\in BC, K \\in AC, L \\in AB$, như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Hãy trình bày cách xác định vị trí trạm y tế $I$ trên bản đồ quy hoạch và giải thích vì sao $IH = IK = IL$.
\\item Biết chu vi khu dân cư $\\Delta ABC$ là $%s\\text{ m}$ và khoảng cách từ $I$ đến mỗi tuyến đường là $%s\\text{ m}$. Tính diện tích khu dân cư $\\Delta ABC$ và tổng độ dài ba lối đi $IH + IK + IL$.
\\end{enumEX}'''
        % (tikz_code, str(P), str(r_val))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Theo định lí về sự đồng quy của ba đường phân giác trong một tam giác, điểm cách đều ba cạnh của $\\Delta ABC$ chính là giao điểm ba đường phân giác của tam giác đó.\\\\
Do vậy, trên bản đồ ta chỉ cần vẽ hai tia phân giác của hai góc bất kì trong $\\Delta ABC$ (chẳng hạn $\\widehat{ABC}$ và $\\widehat{ACB}$), giao điểm của hai tia này chính là vị trí điểm $I$ cần tìm.\\\\
Vì $I$ nằm trên ba tia phân giác nên khoảng cách từ $I$ tới các cạnh $BC, AC, AB$ bằng nhau, tức là $IH = IK = IL$.
\\item Chia $\\Delta ABC$ thành ba tam giác $IAB, IBC, ICA$ có chiều cao tương ứng bằng $IL = IH = IK = %s\\text{ m}$.\\\\
Diện tích khu dân cư $\\Delta ABC$ là:\\\\
$S_{\\Delta ABC} = S_{\\Delta IAB} + S_{\\Delta IBC} + S_{\\Delta ICA} = \\dfrac{1}{2} \\cdot %s \\cdot (AB + BC + CA) = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.\\\\
Tổng độ dài ba lối đi là $IH + IK + IL = 3 \\cdot %s = %s\\text{ m}$.
\\end{enumEX}'''
        % (str(r_val), str(r_val), str(r_val), str(P), str(S), str(r_val), str(tot_path))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

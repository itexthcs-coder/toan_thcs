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

def bt_dang18_p4_b1_c6_ds6(self):
    # Dạng 18: Bài toán thực tế bản vẽ tỉ lệ sân trường hình chữ nhật (TikZ)
    scale_k = random.choice([200, 250, 400, 500])
    if scale_k == 200:
        L_m, W_m = random.choice([(16, 10), (20, 12), (24, 14)])
    elif scale_k == 250:
        L_m, W_m = random.choice([(25, 15), (30, 20), (35, 15)])
    elif scale_k == 400:
        L_m, W_m = random.choice([(32, 20), (40, 24), (48, 28)])
    else:
        L_m, W_m = random.choice([(35, 20), (45, 25), (50, 30)])

    L_cm_draw = (L_m * 100) // scale_k
    W_cm_draw = (W_m * 100) // scale_k
    area_draw = L_cm_draw * W_cm_draw

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.1pt] (0,0) rectangle (4.2,2.2);\n'
        '\\draw[<->, thin] (0,2.5)--(4.2,2.5) node[midway, above] {Bản vẽ: $%s\\text{ cm}$ (thực tế: $%s\\text{ m}$)};\n'
        '\\draw[<->, thin] (4.5,0)--(4.5,2.2) node[midway, right] {Thực tế: $%s\\text{ m}$};\n'
        '\\node at (2.1,1.1) {Sân trường (bản vẽ)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (L_cm_draw, L_m, W_m)
    )

    noidungcauhoi = (
        'Một sân trường hình chữ nhật có chiều dài thực tế $%s\\text{ m}$ và chiều rộng thực tế $%s\\text{ m}$. Trên bản vẽ quy hoạch, chiều dài sân trường được vẽ bằng đoạn thẳng dài $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tỉ lệ bản vẽ (là phân số tối giản biểu thị tỉ số giữa độ dài trên bản vẽ và độ dài thực tế theo cùng đơn vị xăng-ti-mét).\n'
        '\\item Áp dụng quy tắc bằng nhau của hai phân số, tính chiều rộng của sân trường trên bản vẽ và diện tích hình chữ nhật biểu diễn sân trường trên bản vẽ đó.\n'
        '\\end{enumEX}'
        % (L_m, W_m, L_cm_draw, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đổi chiều dài thực tế: $%s\\text{ m} = %s\\text{ cm}$.\\\\\n'
        'Tỉ lệ bản vẽ là phân số tối giản của $\\dfrac{%s}{%s}$ (chia cả tử và mẫu cho $%s$), bằng $\\dfrac{1}{%s}$.\n'
        '\\item Đổi chiều rộng thực tế: $%s\\text{ m} = %s\\text{ cm}$.\\\\\n'
        'Gọi chiều rộng trên bản vẽ là $x$ (cm). Vì tỉ lệ bản vẽ không đổi nên ta có:\\\\\n'
        '$\\dfrac{x}{%s} = \\dfrac{1}{%s} \\Rightarrow x = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình chữ nhật biểu diễn sân trường trên bản vẽ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (L_m, L_m * 100, L_cm_draw, L_m * 100, L_cm_draw, scale_k, W_m, W_m * 100, W_m * 100, scale_k, W_m * 100, scale_k, W_cm_draw, L_cm_draw, W_cm_draw, area_draw)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

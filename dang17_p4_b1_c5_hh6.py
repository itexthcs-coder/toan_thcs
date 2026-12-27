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

def bt_dang17_p4_b1_c5_hh6(self):
    # Dạng 17: Bài toán thực tế gấp giấy cắt dây hoa văn hình thoi trang trí bảng lớp học (TikZ)
    d1 = random.choice([12, 16, 20])
    d2 = random.choice([8, 10])
    while d2 >= d1:
        d2 = 8
    to_dai = d1 + random.choice([2, 4])
    to_rong = d2 + random.choice([2, 4])
    so_luong = random.choice([10, 12, 15, 18])
    chieu_dai_vien = so_luong * d1

    s_1_thoi = (d1 * d2) // 2
    s_to = to_dai * to_rong
    s_thua_1 = s_to - s_1_thoi
    s_tong_hoa = so_luong * s_1_thoi

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n'
        '\\draw[line width=0.8pt, black!45] (0,0) rectangle (2.2,1.4);\n'
        '\\draw[line width=1pt, dashed] (0,-0.25)--(0,1.65) node[above] {Nếp gấp $1$};\n'
        '\\draw[line width=1pt, dashed] (-0.25,0)--(2.45,0) node[right] {Nếp gấp $2$};\n'
        '\\draw[line width=1.1pt] (1.8,0)--(0,1.1);\n'
        '\\node[below] at (0.9,0) {$\\frac{d_1}{2}$};\n'
        '\\node[left] at (0,0.55) {$\\frac{d_2}{2}$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(6.0,0.7)}]\n'
        '\\fill[black!15] (-1.4,0)--(0,0.85)--(1.4,0)--(0,-0.85)--cycle;\n'
        '\\draw[line width=1pt] (-1.4,0)--(0,0.85)--(1.4,0)--(0,-0.85)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (-1.6,0)--(1.6,0);\n'
        '\\draw[line width=0.8pt, dashed] (0,-1.0)--(0,1.0);\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Để trang trí bảng lớp học, một nhóm học sinh dùng các tờ giấy màu hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, gấp đôi $2$ lần theo hai trục đối xứng vuông góc rồi cắt một nét xiên qua hai nếp gấp để tạo bông hoa văn hình thoi có hai đường chéo dài $d_1 = %s\\text{ cm}$ và $d_2 = %s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao khi mở tờ giấy ra, họa tiết thu được là một hình thoi và có đúng $2$ trục đối xứng.\n'
        '\\item Tính diện tích một bông hoa văn hình thoi và phần diện tích giấy màu còn dư lại trên mỗi tờ giấy.\n'
        '\\item Nhóm học sinh cần ghép nối tiếp sát các đỉnh nhọn của các hình thoi (dọc theo đường chéo $d_1$) để trang trí một đường viền dài $%s\\text{ cm}$. Hỏi cần cắt tất cả bao nhiêu bông hoa văn hình thoi và tổng diện tích phần hoa văn trang trí bằng bao nhiêu xăng-ti-mét vuông?\n'
        '\\end{enumEX}'
        % (to_dai, to_rong, d1, d2, tikz, chieu_dai_vien)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi gấp $2$ lần theo hai nếp gấp vuông góc, một đường cắt thẳng tạo thành $4$ cạnh bằng nhau đối xứng qua hai nếp gấp, nên hình mở ra là hình thoi. Vì hai đường chéo có độ dài khác nhau ($%s\\text{ cm} \\neq %s\\text{ cm}$) nên hình thoi thu được không phải hình vuông và chỉ có đúng $2$ trục đối xứng là hai đường thẳng chứa hai đường chéo.\n'
        '\\item Diện tích một bông hoa văn hình thoi là: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích mỗi tờ giấy màu ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Phần diện tích giấy màu còn dư lại trên mỗi tờ là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Số bông hoa văn hình thoi cần cắt để ghép vừa đủ đường viền dài $%s\\text{ cm}$ là: $%s : %s = %s$ (bông).\\\\\n'
        'Tổng diện tích phần hoa văn trang trí trên đường viền là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (d1, d2, d1, d2, s_1_thoi, to_dai, to_rong, s_to, s_to, s_1_thoi, s_thua_1, chieu_dai_vien, chieu_dai_vien, d1, so_luong, so_luong, s_1_thoi, s_tong_hoa)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

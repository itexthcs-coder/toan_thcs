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

def bt_dang20_p4_b1_c5_hh6(self):
    # Dạng 20: Bài toán thực tế ốp gạch hoa văn đối xứng trục trên mảng tường hình chữ nhật (TikZ)
    a = random.choice([4, 5, 6])  # canh vien gach (dm) -> 40cm, 50cm, 60cm
    k_dai = random.choice([6, 8, 10])
    k_cao = random.choice([3, 4, 5])
    while k_cao >= k_dai:
        k_cao = 4
    L = k_dai * a
    W = k_cao * a
    so_vien = k_dai * k_cao
    dt_vien = a * a
    dt_xam_1 = Decimal(dt_vien) / Decimal(2)
    dt_tong_tuong = L * W
    dt_xam_tong = Decimal(so_vien) * dt_xam_1
    gia_vien = random.choice([35, 40, 45, 50])
    tien_gach = so_vien * gia_vien

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n'
        '\\draw[line width=1pt] (0,0) rectangle (2.2,2.2);\n'
        '\\fill[black!20] (1.1,2.2)--(2.2,1.1)--(1.1,0)--(0,1.1)--cycle;\n'
        '\\draw[line width=0.9pt] (1.1,2.2)--(2.2,1.1)--(1.1,0)--(0,1.1)--cycle;\n'
        '\\node[below] at (1.1,-0.15) {Mẫu $1$ viên gạch};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(4.4,0.2)}]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,1.8);\n'
        '\\draw[step=0.6cm, black!40] (0,0) grid (3.6,1.8);\n'
        '\\draw[line width=0.8pt, dashed] (1.8,-0.25)--(1.8,2.05) node[above] {$d_1$};\n'
        '\\draw[line width=0.8pt, dashed] (-0.25,0.9)--(3.85,0.9) node[right] {$d_2$};\n'
        '\\node[below] at (1.8,-0.3) {Mảng tường ốp kín};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một mảng tường hình chữ nhật kích thước dài $%s\\text{ dm}$, cao $%s\\text{ dm}$ được ốp kín bởi các viên gạch trang trí hình vuông cạnh $%s\\text{ dm}$. Trên mỗi viên gạch có hoa văn tô xám ở giữa là hình vuông nối trung điểm bốn cạnh của viên gạch đó (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao mỗi viên gạch đều có $4$ trục đối xứng và tìm số viên gạch cần dùng để ốp kín mảng tường trên.\n'
        '\\item Tính tổng diện tích phần hoa văn tô xám và tổng diện tích phần nền trắng trên toàn bộ mảng tường.\n'
        '\\item Xét toàn bộ mảng tường hình chữ nhật sau khi ốp kín bởi các viên gạch giống hệt nhau trên, mảng tường đó có bao nhiêu trục đối xứng? Nếu mỗi viên gạch có giá $%s$ nghìn đồng thì tổng tiền mua gạch bằng bao nhiêu?\n'
        '\\end{enumEX}'
        % (L, W, a, tikz, gia_vien)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi viên gạch gồm hình vuông lớn và hình vuông nhỏ đồng tâm nối trung điểm bốn cạnh. Cả $2$ đường chéo và $2$ đường thẳng đi qua trung điểm các cặp cạnh đối diện của viên gạch đều chia cả hình vuông lớn và phần hoa văn tô xám thành hai phần chồng khít lên nhau, nên mỗi viên gạch có $4$ trục đối xứng.\\\\\n'
        'Theo chiều dài cần: $%s : %s = %s$ (viên theo mỗi hàng ngang). Theo chiều cao cần: $%s : %s = %s$ (hàng theo chiều cao).\\\\\n'
        'Tổng số viên gạch cần dùng để ốp kín mảng tường là: $%s \\cdot %s = %s$ (viên).\n'
        '\\item Diện tích mỗi viên gạch là: $%s \\cdot %s = %s\\text{ (dm}^2\\text{)}$.\\\\\n'
        'Phần hoa văn tô xám nối trung điểm bốn cạnh có diện tích bằng một nửa diện tích viên gạch, tức bằng $\\dfrac{%s}{2} = %s\\text{ (dm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích phần hoa văn tô xám trên toàn bộ mảng tường là: $%s \\cdot %s = %s\\text{ (dm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích phần nền trắng trên mảng tường bằng: $%s \\cdot %s - %s = %s - %s = %s\\text{ (dm}^2\\text{)}$.\n'
        '\\item Vì các viên gạch giống hệt nhau và đều đối xứng $4$ trục xếp thành lưới chữ nhật kích thước $%s\\text{ dm} \\times %s\\text{ dm}$ ($%s \\neq %s$), toàn bộ mảng tường sau khi ốp vẫn giữ được tính đối xứng theo hai đường thẳng $d_1, d_2$ đi qua trung điểm các cặp cạnh đối diện. Vậy mảng tường có $2$ trục đối xứng.\\\\\n'
        'Tổng tiền mua gạch là: $%s \\cdot %s = %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
        % (L, a, k_dai, W, a, k_cao, k_dai, k_cao, so_vien, a, a, dt_vien, dt_vien, fmt_num(dt_xam_1), so_vien, fmt_num(dt_xam_1), fmt_num(dt_xam_tong), L, W, fmt_num(dt_xam_tong), dt_tong_tuong, fmt_num(dt_xam_tong), fmt_num(dt_xam_tong), L, W, L, W, so_vien, gia_vien, tien_gach)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

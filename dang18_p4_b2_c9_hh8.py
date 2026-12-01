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
        s = f"{val:.6f}".rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return f"\\dfrac{{{val.numerator}}}{{{val.denominator}}}"
    return str(val)

def bt_dang18_p4_b2_c9_hh8(self):
    # Dạng 18: Bài toán thực tế - Trắc địa, bản đồ quy hoạch (c.c.c và đường trung tuyến tương ứng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 2)
        ab_map = Decimal('4.8') * k
        bc_map = Decimal('6.4') * k
        ac_map = Decimal('8.0') * k
        scale_val = 2500
        ab_real = ab_map * 25
        bc_real = bc_map * 25
        ac_real = ac_map * 25
        bm_map = ac_map / 2
        bm_real = bm_map * 25

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (A) at (0,2.4);
\\coordinate (C) at (3.2,0);
\\coordinate (M) at ($(A)!0.5!(C)$);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\draw[line width=1pt, dashed] (B)--(M);
\\fill (A) circle (1pt) node[above left] {$A'$};
\\fill (B) circle (1pt) node[below left] {$B'$};
\\fill (C) circle (1pt) node[below right] {$C'$};
\\fill (M) circle (1pt) node[above right] {$M'$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Trên một bản đồ quy hoạch đô thị có tỉ lệ xích $1 : %s$, một khu đất công viên hình tam giác $A'B'C'$ có độ dài ba cạnh đo được trên giấy lần lượt là $A'B' = %s\\text{ cm}$, $B'C' = %s\\text{ cm}$ và $A'C' = %s\\text{ cm}$. Ở khu đất công viên ngoài thực tế $ABC$, người ta dự định làm một lối đi thẳng nối từ đỉnh $B$ đến trung điểm $M$ của cạnh $AC$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh tam giác thực tế $ABC$ đồng dạng với tam giác $A'B'C'$ trên bản đồ theo trường hợp cạnh – cạnh – cạnh và tìm tỉ số đồng dạng.
\\item Tính độ dài thực tế (theo đơn vị mét) của lối đi $BM$ mà đơn vị thi công cần xây dựng.
\\end{enumEX}""" % (scale_val, fmt_num(ab_map), fmt_num(bc_map), fmt_num(ac_map), tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì bản đồ có tỉ lệ xích $1 : %s$ nên $1\\text{ cm}$ trên bản đồ ứng với $%s\\text{ cm} = 25\\text{ m}$ ngoài thực tế.\\\\
Độ dài các cạnh của khu đất công viên $ABC$ ngoài thực tế là:\\\\
$AB = %s \\cdot 25 = %s\\text{ (m)}$; $BC = %s \\cdot 25 = %s\\text{ (m)}$; $AC = %s \\cdot 25 = %s\\text{ (m)}$.\\\\
Xét $\\Delta ABC$ và $\\Delta A'B'C'$ (cùng đơn vị đo mét, với $A'B' = %s\\text{ m}$, $B'C' = %s\\text{ m}$, $A'C' = %s\\text{ m}$), ta có:\\\\
$\\dfrac{AB}{A'B'} = \\dfrac{BC}{B'C'} = \\dfrac{AC}{A'C'} = %s$.\\\\
Vậy $\\Delta ABC \\sim \\Delta A'B'C'$ (c.c.c) theo tỉ số đồng dạng $k = %s$.
\\item Gọi $M'$ là trung điểm của $A'C'$ trên bản đồ. Xét $\\Delta A'B'C'$ có:\\\\
$A'B'^2 + B'C'^2 = %s^2 + %s^2 = %s + %s = %s = %s^2 = A'C'^2$.\\\\
Theo định lí Pythagore đảo, $\\Delta A'B'C'$ vuông tại $B'$, suy ra đường trung tuyến ứng với cạnh huyền là $B'M' = \\dfrac{A'C'}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\
Vì $\\Delta ABC \\sim \\Delta A'B'C'$ theo tỉ số $k = %s$ và $BM, B'M'$ là hai đường trung tuyến tương ứng nên tỉ số hai đường trung tuyến bằng tỉ số đồng dạng:\\\\
$BM = B'M' \\cdot 25 = %s \\cdot 25 = %s\\text{ (m)}$.\\\\
Bảng quy đổi kích thước từ bản đồ ra thực tế:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Cạnh / Đường & $AB$ & $BC$ & $AC$ & Lối đi $BM$ \\\\
\\hline
Bản đồ ($\\text{cm}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Thực tế ($\\text{m}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}""" % (scale_val, scale_val, fmt_num(ab_map), fmt_num(ab_real), fmt_num(bc_map), fmt_num(bc_real), fmt_num(ac_map), fmt_num(ac_real), fmt_num(ab_map/100), fmt_num(bc_map/100), fmt_num(ac_map/100), scale_val, scale_val, fmt_num(ab_map), fmt_num(bc_map), fmt_num(ab_map**2), fmt_num(bc_map**2), fmt_num(ac_map**2), fmt_num(ac_map), fmt_num(ac_map), fmt_num(bm_map), scale_val, fmt_num(bm_map), fmt_num(bm_real), fmt_num(ab_map), fmt_num(bc_map), fmt_num(ac_map), fmt_num(bm_map), fmt_num(ab_real), fmt_num(bc_real), fmt_num(ac_real), fmt_num(bm_real)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

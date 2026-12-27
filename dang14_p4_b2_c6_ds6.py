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

def bt_dang14_p4_b2_c6_ds6(self):
    # Dạng 14: Mô hình 4 hình chữ nhật chia 5 phần bằng nhau tô màu biểu diễn hỗn số và so sánh (TikZ)
    # Co dinh 4 hinh chu nhat chia 5 phan, thay doi so o to mau trong 11..19 (khong chia het cho 5)
    S_shaded = random.choice([11, 12, 13, 14, 16, 17, 18, 19])
    q_s = S_shaded // 5
    r_s = S_shaded % 5
    # Phan so khac de so sanh: mau 4 hoac 6
    comp_b = random.choice([4, 6])
    comp_a = random.randint(2 * comp_b + 1, 4 * comp_b - 1)
    while math.gcd(comp_a, comp_b) != 1 or Fraction(comp_a, comp_b) == Fraction(S_shaded, 5):
        comp_a = random.randint(2 * comp_b + 1, 4 * comp_b - 1)
    mc = math.lcm(5, comp_b)
    n_s = S_shaded * (mc // 5)
    n_c = comp_a * (mc // comp_b)
    sym_sc = '>' if n_s > n_c else '<'

    # So o can to them hoac bot de dat target_q hon so nguyen (20 o = 4 hinh)
    diff_to_4 = 20 - S_shaded
    f_add = Fraction(diff_to_4, 5)

    # Ve 4 hinh chu nhat xep hang ngang, moi hinh 5 o doc (0.35 x 0.9)
    fill_cmds = []
    draw_cmds = []
    for box in range(4):
        x0 = box * 2.15
        for cell in range(5):
            idx_cell = box * 5 + cell
            cx = x0 + cell * 0.35
            if idx_cell < S_shaded:
                fill_cmds.append('\\fill[black!22] (%.2f,0) rectangle (%.2f,0.85);' % (cx, cx + 0.35))
        draw_cmds.append('\\draw[line width=1pt] (%.2f,0) rectangle (%.2f,0.85);' % (x0, x0 + 1.75))
        for sep in range(1, 5):
            sx = x0 + sep * 0.35
            draw_cmds.append('\\draw[thin] (%.2f,0)--(%.2f,0.85);' % (sx, sx))

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.88, font=\\footnotesize, line join=round, line cap=round]\n'
        '%s\n%s\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % ('\n'.join(fill_cmds), '\n'.join(draw_cmds))
    )

    noidungcauhoi = ('''Quan sát $4$ hình chữ nhật giống hệt nhau dưới đây, mỗi hình chữ nhật (được chọn làm $1$ đơn vị) chia thành $5$ phần bằng nhau:
%s
\\begin{enumEX}[a)]{1}
\\item Viết phân số và hỗn số dương biểu thị tổng phần đã được tô màu. So sánh phần tô màu đó với phân số $\\dfrac{%s}{%s}$.
\\item Cần tô thêm bao nhiêu ô vuông nhỏ nữa để được đúng $4$ hình chữ nhật nguyên? Viết phân số tối giản biểu thị phần tô thêm đó so với $1$ hình chữ nhật đơn vị.
\\end{enumEX}''' % (tikz, comp_a, comp_b))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Mỗi hình chữ nhật gồm $5$ phần bằng nhau, tổng cộng đã tô màu $%s$ phần, nên phân số biểu thị phần tô màu là $\\dfrac{%s}{5}$.\\\\
Có $%s$ hình chữ nhật được tô màu nguyên vẹn và hình tiếp theo được tô $%s$ phần trong $5$ phần, nên hỗn số dương biểu thị phần tô màu là $%s\\dfrac{%s}{5}$.\\\\
Quy đồng mẫu hai phân số $\\dfrac{%s}{5}$ và $\\dfrac{%s}{%s}$ về mẫu chung $%s$:\\\\
$\\dfrac{%s}{5} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $%s\\dfrac{%s}{5} %s \\dfrac{%s}{%s}$.
\\item Tổng số ô nhỏ của $4$ hình chữ nhật là $4 \\cdot 5 = 20$ (ô).\\\\
Số ô nhỏ cần tô thêm để đủ $4$ hình chữ nhật nguyên là: $20 - %s = %s$ (ô).\\\\
Phần tô thêm này ứng với phân số tối giản $\\dfrac{%s}{5}$ hình chữ nhật đơn vị.
\\end{enumEX}''' % (
        S_shaded, S_shaded,
        q_s, r_s, q_s, r_s,
        S_shaded, comp_a, comp_b, mc,
        S_shaded, n_s, mc, comp_a, comp_b, n_c, mc,
        n_s, sym_sc, n_c, q_s, r_s, sym_sc, comp_a, comp_b,
        S_shaded, diff_to_4,
        diff_to_4
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

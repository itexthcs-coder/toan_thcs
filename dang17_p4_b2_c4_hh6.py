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

def bt_dang17_p4_b2_c4_hh6(self):
    # Hanh lang chia thanh 4 o chu nhat giong nhau, moi o dai a m, rong W m
    a_m = random.choice([2, 3])
    W_m = random.choice([2, 4])
    n_o = 4
    L_m = n_o * a_m
    dt_san = L_m * W_m
    dt_1_o = a_m * W_m
    dt_da_thoi = dt_san // 2
    dt_gach_nen = dt_san - dt_da_thoi
    gia_da = random.choice([300, 350, 400])   # nghin dong / m2
    gia_gach = random.choice([180, 200, 220]) # nghin dong / m2
    tong_tien = dt_da_thoi * gia_da + dt_gach_nen * gia_gach

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,1.6);\n'
        '\\draw[line width=1pt, dashed] (1.5,0)--(1.5,1.6) (3.0,0)--(3.0,1.6) (4.5,0)--(4.5,1.6);\n'
        '\\draw[line width=1pt] (0,0.8)--(0.75,1.6)--(1.5,0.8)--(0.75,0)--cycle;\n'
        '\\draw[line width=1pt] (1.5,0.8)--(2.25,1.6)--(3.0,0.8)--(2.25,0)--cycle;\n'
        '\\draw[line width=1pt] (3.0,0.8)--(3.75,1.6)--(4.5,0.8)--(3.75,0)--cycle;\n'
        '\\draw[line width=1pt] (4.5,0.8)--(5.25,1.6)--(6.0,0.8)--(5.25,0)--cycle;\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một sảnh hành lang hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$ được chia thành $4$ ô chữ nhật bằng nhau dọc theo chiều dài. Trong mỗi ô chữ nhật, người ta lát một viên đá hoa cương hình thoi có $4$ đỉnh nằm tại điểm chính giữa $4$ cạnh của ô đó; các phần góc còn lại được lát gạch nền màu sáng (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích toàn bộ sảnh hành lang và diện tích mỗi ô chữ nhật.\n'
        '\\item Tính tổng diện tích phần lát đá hoa cương hình thoi và tổng diện tích phần lát gạch nền.\n'
        '\\item Biết giá lát đá hoa cương hình thoi là $%s\\,000$ đồng/$\\text{m}^2$ và giá lát gạch nền là $%s\\,000$ đồng/$\\text{m}^2$. Tính tổng chi phí lát toàn bộ sảnh hành lang trên.\n'
        '\\end{enumEX}' % (L_m, W_m, tikz, gia_da, gia_gach)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích toàn bộ sảnh hành lang là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích của mỗi ô chữ nhật là: $%s : 4 = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Trong mỗi ô chữ nhật, hình thoi có diện tích bằng một nửa diện tích ô chữ nhật đó, tức là bằng $%s : 2 = %s\\text{ (m}^2\\text{)}$ (hoặc cả $4$ hình thoi chiếm đúng một nửa diện tích cả sảnh).\\\\\n'
        'Tổng diện tích phần lát đá hình thoi là: $%s : 2 = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Tổng diện tích phần lát gạch nền là: $%s - %s = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Tiền lát đá hoa cương hình thoi là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\\\\\n'
        'Tiền lát gạch nền là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\\\\\n'
        'Tổng chi phí lát toàn bộ sảnh hành lang là: $%s\\,000 + %s\\,000 = %s\\,000$ (đồng).\n'
        '\\end{enumEX}' % (
            L_m, W_m, dt_san, dt_san, dt_1_o,
            dt_1_o, fmt_num(Fraction(dt_1_o, 2)), dt_san, dt_da_thoi, dt_san, dt_da_thoi, dt_gach_nen,
            dt_da_thoi, gia_da, dt_da_thoi * gia_da,
            dt_gach_nen, gia_gach, dt_gach_nen * gia_gach,
            dt_da_thoi * gia_da, dt_gach_nen * gia_gach, tong_tien
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang19_p4_b1_c4_hh6(self):
    # San L x W (m), gach hinh vuong canh 50 cm (0,5m) va 40 cm (0,4m)
    # Chon L, W la boi cua 2m (de chia het cho ca 0,5m va 0,4m!) -> L in {4, 6, 8, 10}, W in {2, 4}
    W_m = random.choice([2, 4])
    L_m = random.choice([6, 8, 10])
    L_cm, W_cm = L_m * 100, W_m * 100
    dt_san = L_m * W_m
    cv_san = 2 * (L_m + W_m)
    so_50 = (L_cm // 50) * (W_cm // 50)
    so_40 = (L_cm // 40) * (W_cm // 40)
    du_phong = random.choice([2, 4, 5])
    gia_50 = random.choice([50, 60, 70]) # nghin dong / vien
    gia_40 = random.choice([32, 36, 40]) # nghin dong / vien
    gia_vien = random.choice([25, 30])   # nghin dong / met
    tien_p1 = (so_50 + du_phong) * gia_50 + cv_san * gia_vien
    tien_p2 = (so_40 + du_phong) * gia_40 + cv_san * gia_vien
    hieu = abs(tien_p1 - tien_p2)
    ket_luan = 'phương án dùng gạch cạnh $50\\text{ cm}$' if tien_p1 < tien_p2 else ('phương án dùng gạch cạnh $40\\text{ cm}$' if tien_p2 < tien_p1 else 'hai phương án có tổng chi phí bằng nhau')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.5,0);\n'
        '\\coordinate (C) at (4.5,2.2);\n'
        '\\coordinate (D) at (0,2.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0.55,0)--(0.55,2.2) (0,0.55)--(4.5,0.55);\n'
        '\\node[below] at (2.25,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,1.1) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (L_m, W_m)
    )

    noidungcauhoi = (
        'Một khoảng sân hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$ (như hình vẽ). Gia đình cần lát kín nền sân bằng một loại gạch hình vuông và lắp thêm đường nẹp viền chạy xung quanh chu vi sân. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích và chu vi của khoảng sân.\n'
        '\\item Tính số viên gạch tối thiểu cần dùng để lát kín sân theo hai loại gạch: loại $1$ hình vuông cạnh $50\\text{ cm}$ và loại $2$ hình vuông cạnh $40\\text{ cm}$ (coi mạch vữa không đáng kể).\n'
        '\\item Mỗi phương án đều mua dự phòng thêm $%s$ viên gạch. Biết giá gạch loại $1$ là $%s\\,000$ đồng/viên, giá gạch loại $2$ là $%s\\,000$ đồng/viên và giá nẹp viền là $%s\\,000$ đồng/m. Tính tổng chi phí của từng phương án và cho biết phương án nào tiết kiệm hơn (nếu khác nhau, chênh lệch bao nhiêu tiền)?\n'
        '\\end{enumEX}' % (L_m, W_m, tikz, du_phong, gia_50, gia_40, gia_vien)
    )

    if tien_p1 != tien_p2:
        kl_str = 'Vậy %s tiết kiệm hơn và tiết kiệm được $%s\\,000$ đồng.' % (ket_luan, hieu)
    else:
        kl_str = 'Vậy hai phương án có chi phí bằng nhau.'

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích khoảng sân là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Chu vi khoảng sân là: $2 \\cdot (%s + %s) = %s\\text{ (m)}$.\n'
        '\\item Đổi $%s\\text{ m} = %s\\text{ cm}$, $%s\\text{ m} = %s\\text{ cm}$.\\\\\n'
        '- Với gạch loại $1$ (cạnh $50\\text{ cm}$): số viên gạch theo chiều dài là $%s : 50 = %s$, theo chiều rộng là $%s : 50 = %s$. Tổng số viên là: $%s \\cdot %s = %s$ (viên).\\\\\n'
        '- Với gạch loại $2$ (cạnh $40\\text{ cm}$): số viên gạch theo chiều dài là $%s : 40 = %s$, theo chiều rộng là $%s : 40 = %s$. Tổng số viên là: $%s \\cdot %s = %s$ (viên).\n'
        '\\item Chi phí lắp nẹp viền xung quanh sân là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\\\\\n'
        '- Tổng chi phí phương án $1$ (mua $%s + %s = %s$ viên): $%s \\cdot %s\\,000 + %s\\,000 = %s\\,000$ (đồng).\\\\\n'
        '- Tổng chi phí phương án $2$ (mua $%s + %s = %s$ viên): $%s \\cdot %s\\,000 + %s\\,000 = %s\\,000$ (đồng).\\\\\n'
        '%s\n'
        '\\end{enumEX}' % (
            L_m, W_m, dt_san, L_m, W_m, cv_san,
            L_m, L_cm, W_m, W_cm,
            L_cm, L_cm // 50, W_cm, W_cm // 50, L_cm // 50, W_cm // 50, so_50,
            L_cm, L_cm // 40, W_cm, W_cm // 40, L_cm // 40, W_cm // 40, so_40,
            cv_san, gia_vien, cv_san * gia_vien,
            so_50, du_phong, so_50 + du_phong, so_50 + du_phong, gia_50, cv_san * gia_vien, tien_p1,
            so_40, du_phong, so_40 + du_phong, so_40 + du_phong, gia_40, cv_san * gia_vien, tien_p2,
            kl_str
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

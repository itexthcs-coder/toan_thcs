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

def bt_dang16_p4_b3_c4_hh6(self):
    # (d, r, a1_cm, p1, a2_cm, p2) đảm bảo chia hết nguyên
    combos = [
        (12, 6, 40, 24000, 60, 56000),
        (10, 6, 50, 35000, 40, 24000),
        (12, 8, 40, 26000, 80, 98000),
        (9, 6, 30, 16000, 50, 42000),
        (12, 9, 30, 15000, 60, 64000),
    ]
    # Kiểm tra 10*6=60m^2 -> 40cm (0.16): 60/0.16 = 375 nguyên! 50cm (0.25): 60/0.25 = 240 nguyên!
    # 9*6=54m^2 -> 30cm (0.09): 54/0.09 = 600 nguyên! 50cm (0.25): 54/0.25 = 216 nguyên!
    # 12*9=108m^2 -> 30cm (0.09): 1200; 60cm (0.36): 300!
    # 12*8=96m^2 -> 40cm (0.16): 600; 80cm (0.64): 150!
    d, r, a1, p1, a2, p2 = random.choice(combos)
    s_phong = d * r
    s1 = Fraction(a1 * a1, 10000)
    s2 = Fraction(a2 * a2, 10000)
    n1 = int(Fraction(s_phong) / s1)
    n2 = int(Fraction(s_phong) / s2)
    t1 = n1 * p1
    t2 = n2 * p2
    chenh = abs(t1 - t2)
    while chenh == 0:
        d, r, a1, p1, a2, p2 = (12, 6, 40, 24000, 60, 56000)
        s_phong = d * r
        s1 = Fraction(a1 * a1, 10000)
        s2 = Fraction(a2 * a2, 10000)
        n1 = int(Fraction(s_phong) / s1)
        n2 = int(Fraction(s_phong) / s2)
        t1 = n1 * p1
        t2 = n2 * p2
        chenh = abs(t1 - t2)

    chon_txt = 'gạch loại A (cạnh $%s\\text{ cm}$)' % a1 if t1 < t2 else 'gạch loại B (cạnh $%s\\text{ cm}$)' % a2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,2.0);\n'
        '\\node[below] at (1.8,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,1.0) {$%s\\text{ m}$};\n'
        '\\node at (1.8,1.0) {Nền phòng};\n'
        '\\draw[line width=1pt] (4.8,0.6) rectangle (5.6,1.4);\n'
        '\\node[below, align=center] at (5.2,0.6) {Loại A\\\\$%s\\text{ cm}$};\n'
        '\\draw[line width=1pt] (7.2,0.5) rectangle (8.2,1.5);\n'
        '\\node[below, align=center] at (7.7,0.5) {Loại B\\\\$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (d, r, a1, a2)
    )

    noidungcauhoi = (
        'Một gia đình cần lát nền cho căn phòng hình chữ nhật dài $%s\\text{ m}$, rộng $%s\\text{ m}$. '
        'Cửa hàng giới thiệu hai loại gạch lát nền hình vuông (coi mạch vữa không đáng kể): '
        'gạch loại A cạnh $%s\\text{ cm}$ giá $%s$ đồng/viên và gạch loại B cạnh $%s\\text{ cm}$ giá $%s$ đồng/viên (như hình minh họa). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích nền phòng và số viên gạch cần mua theo từng loại.\n'
        '\\item Tính tổng số tiền mua gạch ở mỗi phương án và cho biết gia đình nên chọn loại gạch nào để tiết kiệm chi phí hơn (tiết kiệm được bao nhiêu đồng)?\n'
        '\\end{enumEX}' % (d, r, a1, fmt_int(p1), a2, fmt_int(p2), tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích nền căn phòng là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        '- Loại A: Đổi $%s\\text{ cm} = %s\\text{ m}$, diện tích $1$ viên là $%s^2 = %s\\text{ (m}^2\\text{)}$. Số viên cần dùng là: $%s : %s = %s$ (viên).\\\\\n'
        '- Loại B: Đổi $%s\\text{ cm} = %s\\text{ m}$, diện tích $1$ viên là $%s^2 = %s\\text{ (m}^2\\text{)}$. Số viên cần dùng là: $%s : %s = %s$ (viên).\n'
        '\\item Tổng chi phí mua gạch ở mỗi phương án:\\\\\n'
        '- Chọn loại A: $%s \\cdot %s = %s$ (đồng).\\\\\n'
        '- Chọn loại B: $%s \\cdot %s = %s$ (đồng).\\\\\n'
        'Vậy gia đình nên chọn %s để tiết kiệm được $%s$ đồng.\n'
        '\\end{enumEX}'
        % (d, r, s_phong, a1, fmt_num(Fraction(a1, 100)), fmt_num(Fraction(a1, 100)), fmt_num(s1), s_phong, fmt_num(s1), n1,
           a2, fmt_num(Fraction(a2, 100)), fmt_num(Fraction(a2, 100)), fmt_num(s2), s_phong, fmt_num(s2), n2,
           n1, fmt_int(p1), fmt_int(t1), n2, fmt_int(p2), fmt_int(t2), chon_txt, fmt_int(chenh))
    )
    return pack_essay(noidungcauhoi, loigiai)

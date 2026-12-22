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

def bt_dang16_p4_b2_c4_hh6(self):
    a_cm = random.choice([40, 50, 60])
    b_cm = 2 * a_cm
    cv_1_ban_cm = 12 * a_cm
    # a_cm = 50 -> cv = 600 cm = 6 m; a_cm = 40 -> 4,8 m; a_cm = 60 -> 7,2 m
    so_ban = random.choice([5, 10])
    tong_m_dec = (Decimal(str(so_ban * cv_1_ban_cm)) / Decimal('100')).normalize()
    tong_m_str = fmt_num(tong_m_dec)
    gia = random.choice([25, 30, 35])
    tong_tien_dec = tong_m_dec * Decimal(str(gia))
    tong_tien_str = fmt_num(tong_tien_dec)
    cv_tach_3_hex = 18 * a_cm

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-2,0)--(-1.5,0.866)--(-1,0.866)--(1,0.866)--(1.5,0.866)--(2,0)--(1.5,-0.866)--(-1.5,-0.866)--cycle;\n'
        '\\draw[line width=1pt] (-2,0)--(-0.5,0)--(0.5,0)--(2,0);\n'
        '\\draw[line width=1pt] (-1,0.866)--(-0.5,0)--(-1,-0.866);\n'
        '\\draw[line width=1pt] (1,0.866)--(0.5,0)--(1,-0.866);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một trường học trang bị $%s$ chiếc "bàn làm việc đa năng", mỗi chiếc bàn được ghép từ $6$ mặt bàn nhỏ hình thang cân giống hệt nhau có đáy nhỏ và hai cạnh bên đều bằng $%s\\text{ cm}$, đáy lớn bằng $%s\\text{ cm}$ (như hình vẽ Bài tập 4.15). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi đường viền ngoài cùng của một chiếc bàn làm việc đa năng.\n'
        '\\item Nhà trường cần dán nẹp cao su bảo vệ dọc theo đường viền ngoài cùng cho cả $%s$ chiếc bàn trên. Tính tổng chiều dài nẹp cao su cần dùng (theo đơn vị mét) và tổng số tiền mua nẹp biết giá mỗi mét nẹp là $%s\\,000$ đồng.\n'
        '\\item Nếu tháo rời $6$ mặt bàn hình thang cân của một chiếc bàn đa năng để ghép thành các bàn hình lục giác đều (mỗi hình lục giác đều gồm $2$ mặt bàn ghép dọc đáy lớn) thì được bao nhiêu bàn lục giác đều và tổng chu vi của chúng tăng thêm bao nhiêu xăng-ti-mét so với chu vi ở câu a)?\n'
        '\\end{enumEX}' % (so_ban, a_cm, b_cm, tikz, so_ban, gia)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đường viền ngoài cùng của một chiếc bàn đa năng gồm $8$ đoạn thẳng độ dài $%s\\text{ cm}$ ở hai đầu trái, phải và $2$ cạnh đáy lớn phía trên, phía dưới dài $%s = 2 \\cdot %s\\text{ cm}$.\\\\\n'
        'Vậy chu vi đường viền ngoài của một chiếc bàn là: $(8 + 2 + 2) \\cdot %s = 12 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Tổng chiều dài nẹp cao su cho $%s$ chiếc bàn là: $%s \\cdot %s = %s\\text{ (cm)} = %s\\text{ m}$.\\\\\n'
        'Tổng số tiền mua nẹp cao su là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\n'
        '\\item Khi ghép cứ $2$ mặt bàn hình thang cân dọc đáy lớn thành $1$ hình lục giác đều cạnh $%s\\text{ cm}$, từ $6$ mặt bàn ta ghép được $6 : 2 = 3$ chiếc bàn hình lục giác đều.\\\\\n'
        'Chu vi mỗi bàn lục giác đều là $6 \\cdot %s = %s\\text{ (cm)}$, nên tổng chu vi cả $3$ bàn là $3 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi tăng thêm so với câu a) là: $%s - %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (
            a_cm, b_cm, a_cm, a_cm, a_cm, cv_1_ban_cm,
            so_ban, so_ban, cv_1_ban_cm, so_ban * cv_1_ban_cm, tong_m_str,
            tong_m_str, gia, tong_tien_str,
            a_cm, a_cm, 6 * a_cm, 6 * a_cm, cv_tach_3_hex,
            cv_tach_3_hex, cv_1_ban_cm, 6 * a_cm
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

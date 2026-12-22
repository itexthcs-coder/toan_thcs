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

def bt_dang18_p4_b3_c4_hh6(self):
    a = randint(20, 30)
    b = a + 2 * randint(5, 9)
    h = 2 * randint(8, 12)
    c_ben = h + randint(2, 5)
    cong = random.choice([2, 3, 4])
    d1 = randint(10, 14)
    d2 = randint(6, 10)
    if (d1 * d2) % 2 != 0:
        d2 += 1
    cv_vuon = a + b + 2 * c_ben
    rao = cv_vuon - cong
    s_thang = ((a + b) * h) // 2
    s_ho = (d1 * d2) // 2
    s_rau = s_thang - s_ho
    nang_suat = Fraction(random.choice([12, 15, 18, 25]), 10)
    ns_str = fmt_num(nang_suat)
    san_luong = s_rau * nang_suat

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(5.6,0)--(4.5,2.4)--(1.1,2.4)--cycle;\n'
        '\\draw[line width=1pt] (2.2,1.1)--(3.1,1.7)--(4.0,1.1)--(3.1,0.5)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1.2,2.4)--(1.2,0);\n'
        '\\node[above] at (2.8,2.4) {$%s\\text{ m}$};\n'
        '\\node[below] at (2.8,0) {$%s\\text{ m}$};\n'
        '\\node[right] at (1.2,1.2) {$%s\\text{ m}$};\n'
        '\\node at (3.1,1.1) {Hồ cá};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, h)
    )

    noidungcauhoi = (
        'Một khu vườn hình thang cân có đáy nhỏ dài $%s\\text{ m}$, đáy lớn dài $%s\\text{ m}$, chiều cao $%s\\text{ m}$ và hai cạnh bên mỗi cạnh dài $%s\\text{ m}$. '
        'Ở giữa vườn người ta đào một hồ cá hình thoi có hai đường chéo dài $%s\\text{ m}$ và $%s\\text{ m}$ (như hình vẽ), phần đất còn lại dùng để trồng rau sạch. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Người ta làm hàng rào bao quanh khu vườn và chừa lại một lối cổng rộng $%s\\text{ m}$. Tính độ dài hàng rào cần làm và diện tích hồ cá.\n'
        '\\item Tính diện tích phần đất trồng rau sạch và tổng sản lượng rau thu hoạch được trong một vụ, biết năng suất mỗi mét vuông đạt $%s\\text{ kg}$ rau.\n'
        '\\end{enumEX}' % (a, b, h, c_ben, d1, d2, tikz, cong, ns_str)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi khu vườn hình thang cân là: $%s + %s + 2 \\cdot %s = %s\\text{ (m)}$.\\\\\n'
        'Độ dài hàng rào cần làm (sau khi chừa cổng $%s\\text{ m}$) là: $%s - %s = %s\\text{ (m)}$.\\\\\n'
        'Diện tích hồ cá hình thoi là: $S_{\\text{hồ}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Diện tích toàn bộ khu vườn hình thang cân là: $S_{\\text{vườn}} = \\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích phần đất trồng rau là: $S_{\\text{rau}} = %s - %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Sản lượng rau thu hoạch được trong một vụ là: $%s \\cdot %s = %s\\text{ (kg)}$.\n'
        '\\end{enumEX}'
        % (a, b, c_ben, cv_vuon, cong, cv_vuon, cong, rao, d1, d2, s_ho,
           a, b, h, s_thang, s_thang, s_ho, s_rau, s_rau, ns_str, fmt_num(san_luong))
    )
    return pack_essay(noidungcauhoi, loigiai)

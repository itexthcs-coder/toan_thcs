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

def bt_dang9_p4_b3_c4_hh6(self):
    a = randint(14, 24)
    b = randint(10, a - 2)
    m = randint(4, a - 5)
    n = randint(3, b - 4)
    cv = 2 * (a + b)
    s_bd = a * b
    s_kh = m * n
    s_con = s_bd - s_kh
    s_trai = (a - m) * b
    s_phai = m * (b - n)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(3.6,0)--(3.6,1.4)--(2.2,1.4)--(2.2,2.4)--(0,2.4)--cycle;\n'
        '\\draw[line width=1pt, dashed] (2.2,2.4)--(3.6,2.4)--(3.6,1.4);\n'
        '\\node[below] at (1.8,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.2) {$%s\\text{ cm}$};\n'
        '\\node[above] at (2.9,2.4) {$%s\\text{ cm}$};\n'
        '\\node[right] at (3.6,1.9) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, m, n)
    )

    noidungcauhoi = (
        'Từ một hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, người ta khoét đi ở góc trên bên phải một hình chữ nhật nhỏ kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao chu vi của đa giác còn lại vẫn bằng chu vi hình chữ nhật ban đầu và tính chu vi đó.\n'
        '\\item Tính diện tích của đa giác còn lại theo hai cách.\n'
        '\\end{enumEX}' % (a, b, m, n, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi khoét hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ ở góc trên bên phải, đoạn biên mới thụt vào nằm ngang có độ dài đúng bằng $%s\\text{ cm}$ (bù cho đoạn bị cắt ở cạnh trên) '
        'và đoạn biên mới thẳng đứng có độ dài đúng bằng $%s\\text{ cm}$ (bù cho đoạn bị cắt ở cạnh phải).\\\\\n'
        'Vậy chu vi đa giác còn lại bằng chu vi hình chữ nhật ban đầu và bằng: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\item Tính diện tích đa giác còn lại theo hai cách:\\\\\n'
        '- Cách 1 (Bù trừ): Diện tích hình chữ nhật ban đầu là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$; diện tích phần bị khoét là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$. Diện tích phần còn lại là $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cách 2 (Chia dọc): Chia đa giác thành hình chữ nhật bên trái kích thước $(%s - %s) \\times %s = %s \\times %s$ (diện tích $%s\\text{ cm}^2$) và hình chữ nhật bên phải kích thước $%s \\times (%s - %s) = %s \\times %s$ (diện tích $%s\\text{ cm}^2$). Tổng diện tích là $%s + %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (m, n, m, n, a, b, cv, a, b, s_bd, m, n, s_kh, s_bd, s_kh, s_con,
           a, m, b, a - m, b, s_trai, m, b, n, m, b - n, s_phai, s_trai, s_phai, s_con)
    )
    return pack_essay(noidungcauhoi, loigiai)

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

def bt_dang6_p4_b3_c4_hh6(self):
    a = randint(14, 24)
    b = randint(10, a - 2)
    k = random.choice([2, 3])
    cv_bd = 2 * (a + b)
    s_bd = a * b
    s_4goc = 4 * k * k
    s_con = s_bd - s_4goc
    r_giua = a - 2 * k
    s_giua = r_giua * b
    s_2ben = 2 * k * (b - 2 * k)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0.4,0)--(3.2,0)--(3.2,0.4)--(3.6,0.4)--(3.6,1.8)--(3.2,1.8)--(3.2,2.2)--(0.4,2.2)--(0.4,1.8)--(0,1.8)--(0,0.4)--(0.4,0.4)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0,0.4)--(0,0)--(0.4,0) (3.2,0)--(3.6,0)--(3.6,0.4) (3.6,1.8)--(3.6,2.2)--(3.2,2.2) (0.4,2.2)--(0,2.2)--(0,1.8);\n'
        '\\node[below] at (1.8,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,1.1) {$%s\\text{ cm}$};\n'
        '\\node[above] at (0.2,2.2) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, k)
    )

    noidungcauhoi = (
        'Cho một tấm bìa hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$. Ở bốn góc của tấm bìa, người ta cắt bỏ đi bốn hình vuông bằng nhau có cạnh là $%s\\text{ cm}$ (như phần nét đứt trong hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi của tấm bìa còn lại và giải thích vì sao chu vi đó bằng chu vi tấm bìa hình chữ nhật ban đầu.\n'
        '\\item Tính diện tích của phần bìa còn lại bằng hai cách (cách bù trừ và cách chia hình).\n'
        '\\end{enumEX}' % (a, b, k, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi cắt đi mỗi hình vuông cạnh $%s\\text{ cm}$ ở một góc, ta mất đi $2$ đoạn cạnh dài $%s\\text{ cm}$ ở góc ngoài nhưng lại xuất hiện $2$ đoạn cạnh mới dài $%s\\text{ cm}$ ở góc trong.\\\\\n'
        'Do đó tổng độ dài đường bao xung quanh không đổi, chu vi tấm bìa còn lại bằng chu vi ban đầu: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\item Tính diện tích phần bìa còn lại theo hai cách:\\\\\n'
        '- Cách 1 (Bù trừ): Diện tích ban đầu là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$. Diện tích $4$ hình vuông bị cắt là $4 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$. Diện tích phần còn lại là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Cách 2 (Chia hình): Chia tấm bìa còn lại theo chiều dọc thành một hình chữ nhật ở giữa kích thước $(%s - 2\\cdot %s) \\times %s = %s \\times %s$ (diện tích $%s\\text{ cm}^2$) và hai hình chữ nhật nhỏ ở hai bên cùng có kích thước $%s \\times (%s - 2\\cdot %s) = %s \\times %s$ (tổng diện tích $%s\\text{ cm}^2$). Tổng diện tích là $%s + %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (k, k, k, a, b, cv_bd, a, b, s_bd, k, s_4goc, s_bd, s_4goc, s_con,
           a, k, b, r_giua, b, s_giua, k, b, k, k, b - 2 * k, s_2ben, s_giua, s_2ben, s_con)
    )
    return pack_essay(noidungcauhoi, loigiai)

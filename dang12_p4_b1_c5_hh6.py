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

def bt_dang12_p4_b1_c5_hh6(self):
    # Dạng 12: So sánh hai cách gấp đôi tấm bìa chữ nhật theo hai trục đối xứng (TikZ)
    a = random.choice([12, 14, 16, 18])
    b = random.choice([6, 8, 10])
    while b >= a:
        b = 8
    x = random.choice([2, 3])
    y = random.choice([3, 4])
    while x >= a // 2 or y >= b:
        x = 2
        y = 3

    p1 = 2 * (a // 2 + b)
    p2 = 2 * (a + b // 2)
    hieu = p2 - p1
    s_bo = x * y  # 2 tam giac vuong canh x, y -> tong dien tich = x * y
    s_con = a * b - s_bo

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.8pt, black!40, dashed] (0,2.2)--(2.0,2.2)--(2.0,0);\n'
        '\\draw[line width=1.1pt] (0,0)--(2.0,0)--(2.0,1.2)--(1.2,2.2)--(0,2.2);\n'
        '\\draw[line width=1pt, dashed] (0,-0.3)--(0,2.5) node[above] {Nếp gấp $d_1$};\n'
        '\\node[above] at (1.6,2.2) {$%s\\text{ cm}$};\n'
        '\\node[right] at (2.0,1.7) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (x, y)
    )

    noidungcauhoi = (
        'Cho một tấm bìa hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$. Xét hai cách gấp đôi tấm bìa:\\\\\n'
        '- Cách 1: Gấp đôi theo trục đối xứng $d_1$ đi qua trung điểm hai cạnh dài $%s\\text{ cm}$.\\\\\n'
        '- Cách 2: Gấp đôi theo trục đối xứng $d_2$ đi qua trung điểm hai cạnh ngắn $%s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm kích thước và tính chu vi của mảnh bìa hình chữ nhật hai lớp thu được ở mỗi cách gấp.\n'
        '\\item Cách gấp nào tạo ra mảnh bìa hai lớp có chu vi lớn hơn và lớn hơn bao nhiêu xăng-ti-mét?\n'
        '\\item Từ mảnh bìa sau khi gấp theo Cách 1, người ta cắt bỏ góc trên bên phải một tam giác vuông có hai cạnh góc vuông bằng $%s\\text{ cm}$ và $%s\\text{ cm}$ (như hình vẽ) rồi mở phẳng phần còn lại ra. Tính diện tích hình ngũ giác thu được.\n'
        '\\end{enumEX}'
        % (a, b, a, b, tikz, x, y)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item \\textbf{Cách 1:} Cạnh $%s\\text{ cm}$ bị chia đôi thành $\\dfrac{%s}{2} = %s\\text{ cm}$, cạnh $%s\\text{ cm}$ giữ nguyên. Mảnh bìa hai lớp có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ và chu vi là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        '\\textbf{Cách 2:} Cạnh $%s\\text{ cm}$ giữ nguyên, cạnh $%s\\text{ cm}$ bị chia đôi thành $\\dfrac{%s}{2} = %s\\text{ cm}$. Mảnh bìa hai lớp có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ và chu vi là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
        '\\item So sánh $%s\\text{ cm} > %s\\text{ cm}$, nên \\textbf{Cách 2} cho mảnh bìa hai lớp có chu vi lớn hơn và lớn hơn: $%s - %s = %s\\text{ (cm)}$ (đúng bằng hiệu $%s - %s$).\n'
        '\\item Diện tích tấm bìa ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Khi mở ra, hai phần tam giác vuông bị cắt đối xứng qua $d_1$ có tổng diện tích là: $2 \\cdot \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình ngũ giác thu được là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (a, a, a // 2, b, a // 2, b, a // 2, b, p1, a, b, b, b // 2, a, b // 2, a, b // 2, p2, p2, p1, p2, p1, hieu, a, b, a, b, a * b, x, y, x, y, s_bo, a * b, s_bo, s_con)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

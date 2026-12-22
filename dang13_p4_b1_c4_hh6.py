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

def bt_dang13_p4_b1_c4_hh6(self):
    a = random.randint(2, 8)
    cv3 = 4 * (3 * a)
    cv2 = 4 * (2 * a)
    tong_cv = cv3 + 2 * cv2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3,3);\n'
        '\\draw[line width=1pt] (0,0) rectangle (4,3);\n'
        '\\draw[line width=1pt] (1,0)--(1,3) (2,0)--(2,3) (3,0)--(3,3);\n'
        '\\draw[line width=1pt] (0,1)--(4,1) (0,2)--(4,2);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above=3pt] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho lưới hình chữ nhật kích thước $3 \\times 4$ gồm $12$ ô vuông nhỏ bằng nhau có cạnh bằng $%s\\text{ cm}$, trên lưới đánh dấu hai điểm $A$ và $B$ như hình vẽ. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm và thống kê số hình vuông có trong lưới theo ba kích thước: $1 \\times 1$, $2 \\times 2$ và $3 \\times 3$.\n'
        '\\item Tính tổng chu vi của tất cả các hình vuông kích thước $3 \\times 3$ có trong lưới.\n'
        '\\item Chỉ ra ít nhất $2$ cách đi khác nhau từ $A$ đến $B$ dọc theo các đường chéo của các hình vuông nhỏ (kể cả qua trung điểm hoặc đổi hướng giữa các ô vuông nhỏ).\n'
        '\\end{enumEX}' % (a, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Thống kê số hình vuông theo kích thước:\\\\\n'
        '- Loại $1 \\times 1$: có $3 \\cdot 4 = 12$ hình vuông.\\\\\n'
        '- Loại $2 \\times 2$: có $2 \\cdot 3 = 6$ hình vuông.\\\\\n'
        '- Loại $3 \\times 3$: có $1 \\cdot 2 = 2$ hình vuông.\\\\\n'
        'Tổng cộng trong lưới có $12 + 6 + 2 = 20$ hình vuông.\n'
        '\\item Mỗi hình vuông cỡ $3 \\times 3$ có cạnh là $3 \\cdot %s = %s\\text{ (cm)}$ và chu vi là $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì có $2$ hình vuông cỡ $3 \\times 3$ nên tổng chu vi của chúng là: $2 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Hai cách đi từ $A$ đến $B$ theo đường chéo các hình vuông nhỏ:\\\\\n'
        '- \\textit{Cách 1:} Đi thẳng dọc theo $3$ đường chéo của $3$ ô vuông nhỏ trên đường chéo chính từ $A$ đến $B$ (lần lượt qua các ô ở hàng $1$ cột $1$, hàng $2$ cột $2$ và hàng $3$ cột $3$).\\\\\n'
        '- \\textit{Cách 2:} Từ $A$ đi chéo lên-phải qua ô hàng $1$ cột $1$, rẽ chéo xuống-phải qua ô hàng $1$ cột $2$ chạm cạnh đáy, rồi đi chéo lên-phải qua ô hàng $1$ cột $3$ và ô hàng $2$ cột $4$, cuối cùng rẽ chéo lên-trái qua ô hàng $3$ cột $4$ để tới $B$.\n'
        '\\end{enumEX}' % (a, 3 * a, 3 * a, cv3, cv3, 2 * cv3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'biến cố chắc chắn'
    if not any(bools):
        return 'biến cố không thể'
    return 'biến cố ngẫu nhiên'

def bt_dang18_p4_b1_c8_ds7(self):
    # Dạng 18 (Ứng dụng thực tế): Ghép khung gỗ hình chữ nhật từ hai bó thanh gỗ (có vẽ hình TikZ)
    A = random.choice([[2, 3, 4], [3, 4, 5]])
    B = random.choice([[6, 7, 8], [7, 8, 9]])
    areas = sorted(set(a * b for a in A for b in B))
    p_min = 2 * (min(A) + min(B))
    s_max = max(A) * max(B)
    tikz = ('\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4,0);\n'
            '\\coordinate (C) at (4,2.2);\n'
            '\\coordinate (D) at (0,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\node[below] at (2,0) {Chiều dài $y$};\n'
            '\\node[left] at (0,1.1) {Chiều rộng $x$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}')

    noidungcauhoi = ('Một xưởng thủ công có hai bó thanh gỗ: bó $I$ gồm các thanh dài $x \\in A = %s\\text{ (cm)}$ dùng làm chiều rộng, bó $II$ gồm các thanh dài $y \\in B = %s\\text{ (cm)}$ dùng làm chiều dài. Người thợ chọn ngẫu nhiên $1$ thanh ở bó $I$ và $1$ thanh ở bó $II$ để ghép một khung hình chữ nhật $ABCD$.\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Liệt kê tập hợp các giá trị diện tích có thể tạo thành của khung hình chữ nhật.\n'
                     '\\item Phân loại và giải thích các biến cố sau:\\\\\n'
                     '- $E_1$: "Chu vi khung hình chữ nhật lớn hơn hoặc bằng $%s\\text{ cm}$";\\\\\n'
                     '- $E_2$: "Diện tích khung hình chữ nhật lớn hơn $%s\\text{ cm}^2$";\\\\\n'
                     '- $E_3$: "Khung hình ghép được có chiều dài lớn hơn chiều rộng ($y > x$)".\n'
                     '\\end{enumEX}' % (fmt_set(A), fmt_set(B), tikz, p_min, s_max))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Nhân từng chiều rộng $x \\in A$ với chiều dài $y \\in B$, tập các diện tích có thể tạo thành (tính theo $\\text{cm}^2$) là: $%s$.\n'
               '\\item Phân loại các biến cố:\\\\\n'
               '- $E_1$ là \\textbf{biến cố chắc chắn} vì chu vi nhỏ nhất bằng $2 \\cdot (%s + %s) = %s\\text{ (cm)}$, luôn đạt từ $%s\\text{ cm}$ trở lên.\\\\\n'
               '- $E_2$ là \\textbf{biến cố không thể} vì diện tích lớn nhất có thể là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, không thể vượt quá $%s\\text{ cm}^2$.\\\\\n'
               '- $E_3$ là \\textbf{biến cố chắc chắn} vì phần tử lớn nhất của $A$ là $%s$ nhỏ hơn phần tử nhỏ nhất của $B$ là $%s$.\n'
               '\\end{enumEX}' % (fmt_set(areas), min(A), min(B), p_min, p_min, max(A), max(B), s_max, s_max, max(A), min(B)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

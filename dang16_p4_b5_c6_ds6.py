# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang16_p4_b5_c6_ds6(self):
    # Dạng 16 (Ứng dụng): Bài toán cân thăng bằng tìm khối lượng viên gạch và tính vật liệu (6.50, TikZ)
    while True:
        k_left = random.choice([1, 2])
        n = random.choice([4, 5, 7])
        m = random.choice([i for i in range(2, n) if math.gcd(i, n) == 1])
        coef = Fraction(k_left * n - m, n)
        w = (k_left * n - m) * random.choice([1, 2])
        # So brick_w = w / coef = n * mult -> clean integer or half!
        brick_w = Fraction(w, 1) / coef
        if brick_w.denominator in (1, 2) and float(brick_w) >= 2:
            break

    p_bricks = random.choice([12, 15, 20, 25])
    need_clay = p_bricks * brick_w
    have_clay = int(need_clay) + random.choice([-4, 5, -3, 6])
    if have_clay < 10:
        have_clay = int(need_clay) + 5

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (2.8,0) -- (3.2,0) -- (3,0.4) -- cycle;\n'
        '\\draw[line width=1pt] (0.5,0.4) -- (5.5,0.4);\n'
        '\\draw[line width=1pt] (0.5,0.4) -- (0.5,1.0);\n'
        '\\draw[line width=1pt] (5.5,0.4) -- (5.5,1.0);\n'
        '\\draw[line width=1pt] (-0.5,1.0) rectangle (1.5,2.1);\n'
        '\\node at (0.5,1.55) {%s viên gạch};\n'
        '\\draw[line width=1pt] (3.8,1.0) rectangle (5.4,2.1);\n'
        '\\node at (4.6,1.55) {$\\dfrac{%s}{%s}$ viên};\n'
        '\\draw[line width=1pt] (5.6,1.0) rectangle (6.9,2.1);\n'
        '\\node at (6.25,1.55) {$%s\\text{ kg}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (k_left, m, n, w)

    noidungcauhoi = ('''Trên chiếc cân đang ở vị trí thăng bằng (như hình vẽ): đĩa cân bên trái đặt $%s$ viên gạch giống nhau; đĩa cân bên phải đặt $\\dfrac{%s}{%s}$ viên gạch cùng loại đó và một quả cân nặng $%s\\text{ kg}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính khối lượng của $1$ viên gạch.
\\item Một người thợ có $%s\\text{ kg}$ đất sét định nặn $%s$ viên gạch như thế. Hỏi lượng đất sét đó có đủ dùng hay không, thừa hay thiếu bao nhiêu kilôgam?
\\end{enumEX}''' % (k_left, m, n, w, tikz, have_clay, p_bricks))

    diff = abs(have_clay - need_clay)
    status = ('đủ dùng và còn thừa %s\\text{ kg}' % fmt_num(diff)) if have_clay >= need_clay else ('không đủ dùng và còn thiếu %s\\text{ kg}' % fmt_num(diff))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Gọi khối lượng $1$ viên gạch là $x\\text{ (kg)}$. Vì hai đĩa cân thăng bằng nên:\\\\
$%s x = \\dfrac{%s}{%s} x + %s \\Rightarrow \\left(%s - \\dfrac{%s}{%s}\\right) x = %s \\Rightarrow %s x = %s$.\\\\
Suy ra khối lượng $1$ viên gạch là $x = %s : %s = %s\\text{ (kg)}$.
\\item Khối lượng đất sét cần để làm $%s$ viên gạch là: $%s \\cdot %s = %s\\text{ (kg)}$.\\\\
So sánh với lượng đất sét hiện có ($%s\\text{ kg}$), ta thấy lượng đất sét %s.
\\end{enumEX}''' % (
        k_left if k_left > 1 else '', m, n, w, k_left, m, n, w, fmt_num(coef), w,
        w, fmt_num(coef), fmt_num(brick_w),
        p_bricks, p_bricks, fmt_num(brick_w), fmt_num(need_clay),
        have_clay, status
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

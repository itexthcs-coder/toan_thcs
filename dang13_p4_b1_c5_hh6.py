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

def bt_dang13_p4_b1_c5_hh6(self):
    # Dạng 13: Dãy n hình vuông cạnh a ghép thẳng hàng kèm 2 tam giác đều ở hai đầu (TikZ)
    n = random.choice([3, 4, 5, 6])
    t = random.choice([20, 25, 30, 35, 40])
    a_dec = Decimal(t) / Decimal(10)
    a_str = fmt_num(a_dec)
    dai_dai = fmt_num(Decimal(n) * a_dec)
    cv_dai = fmt_num(Decimal(2 * n + 2) * a_dec)
    cv_ghep = fmt_num(Decimal(2 * n + 4) * a_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (P0) at (0,0);\n'
        '\\coordinate (P1) at (3.6,0);\n'
        '\\coordinate (P2) at (3.6,1.2);\n'
        '\\coordinate (P3) at (0,1.2);\n'
        '\\coordinate (L) at (-1.04,0.6);\n'
        '\\coordinate (R) at (4.64,0.6);\n'
        '\\draw[line width=1pt] (L)--(P0)--(P1)--(R)--(P2)--(P3)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (P0)--(P3) (1.2,0)--(1.2,1.2) (2.4,0)--(2.4,1.2) (P1)--(P2);\n'
        '\\draw[line width=0.8pt, dashed] (-1.3,0.6)--(4.9,0.6) node[right] {$d_1$};\n'
        '\\draw[line width=0.8pt, dashed] (1.8,-0.3)--(1.8,1.5) node[above] {$d_2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Ghép $n$ hình vuông bằng nhau có cạnh $a = %s\\text{ cm}$ sát nhau thành một dải hình chữ nhật nằm ngang, rồi gắn thêm vào hai đầu trái và phải hai tam giác đều cạnh $%s\\text{ cm}$ (như hình minh họa cho trường hợp $n = 3$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với $n = %s$, dải hình chữ nhật gồm $%s$ hình vuông ban đầu có bao nhiêu trục đối xứng? Sau khi gắn thêm hai tam giác đều đối xứng ở hai đầu, hình lục giác dài mới thu được có bao nhiêu trục đối xứng? Hãy mô tả các trục đối xứng đó.\n'
        '\\item Tính chu vi dải hình chữ nhật ban đầu và chu vi hình lục giác dài mới tạo thành (với $n = %s, a = %s\\text{ cm}$) theo hai cách khác nhau.\n'
        '\\item Viết công thức tính chu vi hình lục giác dài thu được theo $n$ (số hình vuông) và $a$ (độ dài cạnh).\n'
        '\\end{enumEX}'
        % (a_str, a_str, tikz, n, n, n, a_str)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dải gồm $%s$ hình vuông ($%s > 1$) là một hình chữ nhật có chiều dài $%s\\text{ cm}$ khác chiều rộng $%s\\text{ cm}$ nên có đúng $2$ trục đối xứng (một trục ngang $d_1$ và một trục đứng $d_2$).\\\\\n'
        'Khi gắn thêm hai tam giác đều cân đối ở hai đầu, cả hai đường thẳng $d_1$ (đi qua hai đỉnh nhọn của hai tam giác đều) và $d_2$ (đi qua chính giữa dải hình) vẫn giữ nguyên tính đối xứng. Vậy hình mới vẫn có đúng $2$ trục đối xứng là $d_1$ và $d_2$.\n'
        '\\item Chu vi dải hình chữ nhật ban đầu là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        '\\textbf{Tính chu vi hình lục giác dài mới theo hai cách:}\\\\\n'
        '- Cách 1 (đếm trực tiếp số đoạn trên đường viền): Biên trên có $%s$ cạnh, biên dưới có $%s$ cạnh, hai đầu nhọn mỗi đầu góp $2$ cạnh (tổng $4$ cạnh). Tổng số đoạn bằng nhau là $%s + %s + 4 = %s$ đoạn. Chu vi là $%s \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '- Cách 2 (dùng chu vi hình chữ nhật cũ): Khi gắn $2$ tam giác đều vào hai đầu, hai cạnh rộng $%s\\text{ cm}$ bị che vào bên trong (giảm $2a$) và thay bởi $4$ cạnh xiên mới (tăng $4a$), nên chu vi tăng thêm $4a - 2a = 2a$. Vậy chu vi hình mới là: $%s + 2 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Với $n$ hình vuông và $2$ tam giác đều ở hai đầu, viền ngoài luôn gồm $n$ cạnh trên, $n$ cạnh dưới và $4$ cạnh ở hai đầu, tức gồm $(2n + 4)$ cạnh độ dài $a$. Công thức tính chu vi là: $C = (2n + 4)a$.\n'
        '\\end{enumEX}'
        % (n, n, dai_dai, a_str, dai_dai, a_str, cv_dai, n, n, n, n, 2 * n + 4, 2 * n + 4, a_str, cv_ghep, a_str, cv_dai, a_str, cv_ghep)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

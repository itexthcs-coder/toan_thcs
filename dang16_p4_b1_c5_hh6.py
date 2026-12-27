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

def bt_dang16_p4_b1_c5_hh6(self):
    # Dạng 16: Bài toán thực tế thiết kế mặt tiền cổng vòm kiến trúc đối xứng (TikZ)
    a = random.choice([3, 4, 5])
    b = a - random.choice([1, 2])
    h1 = random.choice([3, 4])
    h2 = random.choice([2, 3])
    c = random.choice([3, 4])
    while c <= h2:
        c = h2 + 1
    gia = random.choice([60, 75, 80, 90])

    day_duoi = 2 * a
    day_tren = 2 * b
    s_hcn = day_duoi * h1
    s_thang = ((day_duoi + day_tren) * h2) // 2
    s_tong = s_hcn + s_thang
    vien = day_tren + 2 * c + 2 * h1
    tien = s_tong * gia

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (4.4,2.0);\n'
        '\\coordinate (A) at (0,2.0);\n'
        '\\coordinate (E) at (1.1,3.3);\n'
        '\\coordinate (F) at (3.3,3.3);\n'
        '\\draw[line width=1.1pt] (D)--(A)--(E)--(F)--(B)--(C)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(B);\n'
        '\\draw[line width=0.9pt, dashed] (2.2,-0.3)--(2.2,3.7) node[above] {$d$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (F) circle (1pt) node[above right] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một công trình cổng chào có mặt tiền đối xứng gồm phần thân dưới là hình chữ nhật $ABCD$ (chiều rộng $CD = %s\\text{ m}$, chiều cao $AD = %s\\text{ m}$) và phần mái phía trên là hình thang cân $ABFE$ (đáy nhỏ $EF = %s\\text{ m}$, cạnh bên $AE = BF = %s\\text{ m}$, chiều cao mái $%s\\text{ m}$, như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ ra trục đối xứng chung của toàn bộ mặt tiền cổng chào và giải thích ý nghĩa của tính đối xứng trục đó trong thiết kế.\n'
        '\\item Tính tổng độ dài đường viền phía trên mặt đất (gồm $DA, AE, EF, FB, BC$) và tổng diện tích bề mặt của mặt tiền cổng chào.\n'
        '\\item Người ta sơn trang trí toàn bộ mặt tiền đó với chi phí $%s$ nghìn đồng cho mỗi mét vuông. Tính tổng số tiền sơn công trình trên.\n'
        '\\end{enumEX}'
        % (day_duoi, h1, day_tren, c, h2, tikz, gia)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trục đối xứng chung của toàn bộ mặt tiền cổng chào là đường thẳng thẳng đứng $d$ đi qua trung điểm của $EF$, $AB$ và $CD$.\\\\\n'
        'Tính đối xứng qua trục $d$ giúp cổng chào cân đối hai bên trái-phải, hài hòa về thẩm mĩ và phân bố lực đều lên hai trụ đứng $AD, BC$.\n'
        '\\item Tổng độ dài viền phía trên mặt đất là: $%s + %s + %s + %s + %s = %s\\text{ (m)}$.\\\\\n'
        'Diện tích phần thân hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích phần mái hình thang cân $ABFE$ là: $\\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Tổng diện tích mặt tiền cổng chào là: $%s + %s = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Tổng số tiền sơn công trình là: $%s \\cdot %s = %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
        % (h1, c, day_tren, c, h1, vien, day_duoi, h1, s_hcn, day_duoi, day_tren, h2, s_thang, s_hcn, s_thang, s_tong, s_tong, gia, tien)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang19_p4_b1_c5_hh6(self):
    # Dạng 19: Bài toán thực tế thiết kế mặt bàn gỗ hội nghị hình lục giác đều kèm hệ thanh nẹp thép (TikZ)
    a = random.choice([6, 8, 10])  # canh dm (60cm, 80cm, 1m)
    s_1_x2 = random.choice([31, 55, 86])  # ~15.5, 27.5, 43 dm^2 tuy theo a
    if a == 6:
        s_1 = Decimal('15.6')
    elif a == 8:
        s_1 = Decimal('27.7')
    else:
        s_1 = Decimal('43.3')

    cv_ban = 6 * a
    tong_nep = 3 * (2 * a)
    s_ban = Decimal(6) * s_1
    gia_vien = random.choice([25, 30, 35])
    gia_thep = random.choice([40, 45, 50])
    tien_vien = cv_ban * gia_vien
    tien_thep = tong_nep * gia_thep
    tong_tien = tien_vien + tien_thep

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (120:1.7);\n'
        '\\coordinate (B) at (60:1.7);\n'
        '\\coordinate (C) at (0:1.7);\n'
        '\\coordinate (D) at (-60:1.7);\n'
        '\\coordinate (E) at (-120:1.7);\n'
        '\\coordinate (F) at (180:1.7);\n'
        '\\fill[black!10] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1.1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1.0pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một xưởng mộc thiết kế mặt bàn gỗ hội nghị hình lục giác đều $ABCDEF$ tâm $O$ có độ dài cạnh bằng $%s\\text{ dm}$. Ở mặt dưới bàn, người thợ lắp $3$ thanh nẹp thép gia cường chạy dọc theo ba đường chéo chính $AD, BE, CF$, chia mặt bàn thành $6$ tam giác đều nhỏ bằng nhau mà mỗi tam giác nhỏ có diện tích gần đúng là $%s\\text{ dm}^2$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mặt bàn kèm ba thanh nẹp thép có bao nhiêu trục đối xứng? Giải thích vì sao việc đặt ba thanh nẹp dọc theo $AD, BE, CF$ giúp bàn cân bằng đối xứng.\n'
        '\\item Tính chu vi đường viền bo quanh mặt bàn, tổng chiều dài ba thanh nẹp thép và tổng diện tích mặt bàn gỗ.\n'
        '\\item Biết giá làm nẹp viền bo quanh cạnh bàn là $%s$ nghìn đồng/$\\text{dm}$ và giá lắp thanh nẹp thép là $%s$ nghìn đồng/$\\text{dm}$. Tính tổng chi phí làm nẹp viền và thanh nẹp thép cho chiếc bàn trên.\n'
        '\\end{enumEX}'
        % (a, fmt_num(s_1), tikz, gia_vien, gia_thep)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mặt bàn kèm ba thanh nẹp thép có đúng $6$ trục đối xứng (gồm $3$ đường thẳng chứa ba thanh nẹp $AD, BE, CF$ và $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện của lục giác đều).\\\\\n'
        'Vì cả ba thanh nẹp đều đi qua tâm $O$ và nằm trên $3$ trục đối xứng nên trọng lượng phân bố đều đặn quanh tâm $O$, tạo sự cân bằng chắc chắn cho mặt bàn.\n'
        '\\item Chu vi đường viền bo quanh mặt bàn là: $6 \\cdot %s = %s\\text{ (dm)}$.\\\\\n'
        'Mỗi thanh nẹp thép chạy dọc theo đường chéo chính dài $2 \\cdot %s = %s\\text{ (dm)}$, nên tổng chiều dài ba thanh nẹp thép là: $3 \\cdot %s = %s\\text{ (dm)}$.\\\\\n'
        'Diện tích mặt bàn gỗ là: $6 \\cdot %s = %s\\text{ (dm}^2\\text{)}$.\n'
        '\\item Chi phí làm nẹp viền bo quanh cạnh bàn là: $%s \\cdot %s = %s$ (nghìn đồng).\\\\\n'
        'Chi phí lắp ba thanh nẹp thép là: $%s \\cdot %s = %s$ (nghìn đồng).\\\\\n'
        'Tổng chi phí làm nẹp viền và thanh nẹp thép là: $%s + %s = %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
        % (a, cv_ban, a, 2 * a, 2 * a, tong_nep, fmt_num(s_1), fmt_num(s_ban), cv_ban, gia_vien, tien_vien, tong_nep, gia_thep, tien_thep, tien_vien, tien_thep, tong_tien)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

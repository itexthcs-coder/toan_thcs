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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang9_p4_b2_c10_hh7(self):
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]
    a, b, c = random.choice(triples)
    h = random.randint(6, 15)
    v_hop = a * b * h
    v_moi = Fraction(v_hop, 2)
    s_day_moi = Fraction(a * b, 2)
    sxq_moi = (a + b + c) * h
    stp_moi = sxq_moi + 2 * s_day_moi
    stp_hop = 2 * (a * b + b * h + a * h)
    s_tang = 2 * c * h

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (3.6,0);\n"
        "\\coordinate (D) at (4.8,1.1);\n"
        "\\coordinate (A) at (1.2,1.1);\n"
        "\\coordinate (B1) at (0,2.5);\n"
        "\\coordinate (C1) at (3.6,2.5);\n"
        "\\coordinate (D1) at (4.8,3.6);\n"
        "\\coordinate (A1) at (1.2,3.6);\n"
        "\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1) (A1)--(C1);\n"
        "\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1) (A)--(C);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\fill (A1) circle (1pt) node[above] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[below right] {$C'$};\n"
        "\\fill (D1) circle (1pt) node[above right] {$D'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        """Cho một khối gỗ hình hộp chữ nhật $ABCD.A'B'C'D'$ có kích thước đáy $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, đường chéo mặt đáy $AC = %s\\text{ cm}$ và chiều cao $AA' = %s\\text{ cm}$ (như hình vẽ). Người ta cưa khối gỗ dọc theo mặt phẳng qua $A, C, C', A'$ để chia thành hai hình lăng trụ đứng tam giác bằng nhau $ABC.A'B'C'$ và $ADC.A'D'C'$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính thể tích và diện tích toàn phần của mỗi hình lăng trụ đứng tam giác tạo thành.
\\item So sánh tổng diện tích toàn phần của hai hình lăng trụ đứng mới với diện tích toàn phần của hình hộp chữ nhật ban đầu và giải thích sự chênh lệch đó.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Mỗi hình lăng trụ đứng tam giác tạo thành có đáy là tam giác vuông với hai cạnh góc vuông $%s\\text{ cm}$, $%s\\text{ cm}$, cạnh huyền $%s\\text{ cm}$ và chiều cao $h = %s\\text{ cm}$.\\\\
Diện tích một đáy tam giác vuông là: $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích mỗi hình lăng trụ đứng tam giác là: $V_1 = S_{\\text{đáy}} \\cdot h = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Diện tích xung quanh mỗi hình lăng trụ đứng là: $S_{\\text{xq}} = (%s + %s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần mỗi hình lăng trụ đứng là: $S_{\\text{tp1}} = S_{\\text{xq}} + 2S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Tổng diện tích toàn phần của hai hình lăng trụ đứng mới là:\\\\
$2 S_{\\text{tp1}} = 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình hộp chữ nhật ban đầu là:\\\\
$S_{\\text{tp, hộp}} = 2 \\cdot (%s \\cdot %s + %s \\cdot %s + %s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.\\\\
Ta thấy tổng diện tích toàn phần của hai lăng trụ lớn hơn diện tích toàn phần hình hộp ban đầu là:\\\\
$%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Giải thích: Khi cưa theo mặt phẳng $ACC'A'$, ta tạo thêm hai mặt cắt là hai hình chữ nhật bằng nhau có kích thước $AC = %s\\text{ cm}$ và $AA' = %s\\text{ cm}$, có tổng diện tích đúng bằng $2 \\cdot (%s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h),
           str(a), str(b), fmt_num(s_day_moi),
           fmt_num(s_day_moi), str(h), fmt_num(v_moi),
           str(a), str(b), str(c), str(h), str(sxq_moi),
           str(sxq_moi), fmt_num(s_day_moi), fmt_num(stp_moi),
           fmt_num(stp_moi), fmt_num(2 * stp_moi),
           str(a), str(b), str(b), str(h), str(a), str(h), str(stp_hop),
           fmt_num(2 * stp_moi), str(stp_hop), str(s_tang),
           str(c), str(h), str(c), str(h), str(s_tang))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

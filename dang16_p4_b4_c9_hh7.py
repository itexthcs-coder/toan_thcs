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

def bt_dang16_p4_b4_c9_hh7(self):
    while True:
        a = random.randint(4, 9)
        b = random.randint(4, 9)
        c = random.randint(4, 9)
        if a + b > c and a + c > b and b + c > a:
            break
    am = 3 * a
    bn = 3 * b
    cp = 3 * c
    tot = am + 2 * b + 2 * c

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2.1,3.9);\n'
        '\\coordinate (M) at (3,0);\n'
        '\\coordinate (N) at (4.05,1.95);\n'
        '\\coordinate (P) at (1.05,1.95);\n'
        '\\coordinate (G) at (2.7,1.3);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M) (B)--(N);\n'
        '\\draw[line width=1pt, dashed] (C)--(P);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[above left] {$P$};\n'
        '\\fill (G) circle (1pt) node[above left] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Một học sinh làm bảng trang trí bằng tấm gỗ mỏng hình tam giác $ABC$ và muốn đặt tấm gỗ nằm thăng bằng trên đầu một trụ đỡ nhọn tại trọng tâm $G$. Bạn ấy đo hai trung điểm $M$ của $BC$, $N$ của $AC$, kẻ hai đoạn thẳng $AM$ và $BN$ cắt nhau tại $G$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Hãy giải thích vì sao điểm $G$ vừa tìm được chính là điểm giữ thăng bằng (trọng tâm) của tấm gỗ và chứng minh tia $CG$ đi qua trung điểm $P$ của cạnh $AB$.
\\item Biết rằng ba đường trung tuyến đo được $AM = %s\\text{ cm}$, $BN = %s\\text{ cm}$, $CP = %s\\text{ cm}$. Bạn ấy muốn dán dây trang trí dọc theo ba đoạn $GA, GB, GC$ và thêm đoạn $GM$. Hãy tính tổng chiều dài dây trang trí cần dùng.
\\end{enumEX}'''
        % (tikz_code, str(am), str(bn), str(cp))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $M$ là trung điểm của $BC$ và $N$ là trung điểm của $AC$ nên $AM, BN$ là hai đường trung tuyến của $\\Delta ABC$.\\\\
Giao điểm $G$ của hai đường trung tuyến $AM$ và $BN$ chính là trọng tâm của $\\Delta ABC$ (điểm giữ thăng bằng của tấm gỗ).\\\\
Theo tính chất ba đường trung tuyến đồng quy tại trọng tâm $G$, đường thẳng đi qua đỉnh $C$ và trọng tâm $G$ cũng chính là đường trung tuyến xuất phát từ đỉnh $C$, do đó tia $CG$ đi qua trung điểm $P$ của cạnh $AB$.
\\item Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GB = \\dfrac{2}{3}BN = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$ và $GC = \\dfrac{2}{3}CP = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Đồng thời $GA + GM = AM = %s\\text{ cm}$.\\\\
Vậy tổng chiều dài dây trang trí cần dùng là $GA + GM + GB + GC = %s + %s + %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(bn), str(2 * b), str(cp), str(2 * c), str(am), str(am), str(2 * b), str(2 * c), str(tot))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

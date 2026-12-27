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

def bt_dang8_p4_b2_c5_hh6(self):
    # Dạng 8: Gấp tờ giấy vuông 3 lần cắt ngôi sao 4 cánh: chứng minh đối xứng và tính chu vi, diện tích (TikZ)
    a = random.choice([6, 8, 10, 12])
    L = 2 * a
    u = random.choice([2, 3, 4])
    while u >= a - 1:
        u = 2
    s_cut_1 = Decimal(u * u) / Decimal(2)
    s_cut = 4 * u * u
    s_rem = L * L - s_cut

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-2.8,-1.2)}]\n'
        '\\draw[line width=1pt] (0,0)--(2.5,0)--(2.5,2.5)--(0,2.5)--cycle;\n'
        '\\fill[black!18] (1.6,0)--(2.5,0)--(2.5,0.9)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (0,0)--(2.5,2.5) (1.6,0)--(2.5,0.9);\n'
        '\\fill (0,0) circle (1pt) node[below left] {$O$};\n'
        '\\fill (1.6,0) circle (1pt) node[below] {$M$};\n'
        '\\fill (2.5,0.9) circle (1pt) node[right] {$N$};\n'
        '\\fill (2.5,0) circle (1pt) node[below right] {$A$};\n'
        '\\node at (1.25,-0.88) {Tờ gấp $8$ lớp};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(3.2,0.05)}]\n'
        '\\draw[line width=1pt] (-1.2,1.2)--(0,0.65)--(1.2,1.2)--(0.65,0)--(1.2,-1.2)--(0,-0.65)--(-1.2,-1.2)--(-0.65,0)--cycle;\n'
        '\\draw[line width=0.7pt, dashed] (0,-1.4)--(0,1.4) (-1.4,0)--(1.4,0);\n'
        '\\fill (0,0) circle (1pt) node[below left=1pt] {$O$};\n'
        '\\node at (0,-1.85) {Hình mở ra};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ một tờ giấy hình vuông cạnh $%s\\text{ cm}$ có tâm đối xứng $O$, bạn Minh gấp đôi theo trục đứng, gấp đôi theo trục ngang thành hình vuông nhỏ cạnh $%s\\text{ cm}$, rồi gấp chéo một lần nữa theo đường chéo đi qua $O$ để thu được hình tam giác vuông $8$ lớp giấy có đỉnh góc vuông tại $A$ (như hình vẽ). Trên cạnh góc vuông ở góc $A$, bạn cắt bỏ phần tam giác vuông cân $AMN$ có $AM = AN = %s\\text{ cm}$ (phần tô xám) rồi mở hết tờ giấy ra để tạo hình ngôi sao $4$ cánh nhọn cân đối. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao hình ngôi sao $4$ cánh mở ra có tâm đối xứng là $O$ và có đúng $4$ trục đối xứng.\n'
        '\\item Tính tổng diện tích $4$ vết lõm bị cắt bỏ và diện tích của hình ngôi sao $4$ cánh còn lại.\n'
        '\\end{enumEX}'
        % (L, a, u, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi mở tờ giấy ra qua $3$ nếp gấp đi qua $O$ (nếp đứng, nếp ngang và các đường chéo qua $O$), vết cắt $MN$ được nhân bản đối xứng qua tất cả các nếp gấp đó để tạo thành hình ngôi sao $4$ cánh đều nhau quanh tâm $O$.\\\\\n'
        'Do đối xứng qua hai nếp gấp vuông góc (trục đứng và trục ngang) nên khi quay hình ngôi sao $4$ cánh nửa vòng ($180^\\circ$) quanh giao điểm $O$, bốn cánh nhọn đổi chỗ từng cặp đối diện và chồng khít lên nhau, tức $O$ là tâm đối xứng của hình. Đồng thời $2$ đường thẳng chứa nếp gấp đứng, ngang và $2$ đường thẳng chéo đi qua bốn đỉnh nhọn đều là trục đối xứng, nên hình có đúng $4$ trục đối xứng.\n'
        '\\item Diện tích tam giác vuông cân $AMN$ cắt bỏ trên $1$ lớp giấy là: $S_{\\triangle AMN} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Vì phần cắt bỏ đi qua $8$ lớp giấy (tạo $4$ vết lõm hình tam giác cân ở giữa $4$ cạnh hình vuông) nên tổng diện tích phần bị cắt bỏ là: $8 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích tờ giấy hình vuông ban đầu là: $%s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Vậy diện tích hình ngôi sao $4$ cánh còn lại là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (u, u, fmt_num(s_cut_1), fmt_num(s_cut_1), s_cut, L, L * L, L * L, s_cut, s_rem)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

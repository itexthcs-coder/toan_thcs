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

def bt_dang17_p4_b1_c4_hh6(self):
    a = random.choice([8, 10, 12, 14, 16])
    cv = 6 * a
    tong_cat = 6 * a
    kem_1cm = random.choice([2, 3, 4])
    tong_kem = cv * kem_1cm
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.05, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (120:1.6);\n'
        '\\coordinate (B) at (60:1.6);\n'
        '\\coordinate (C) at (0:1.6);\n'
        '\\coordinate (D) at (-60:1.6);\n'
        '\\coordinate (E) at (-120:1.6);\n'
        '\\coordinate (F) at (180:1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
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
        'Mặt trên của một chiếc bánh kem có dạng hình lục giác đều $ABCDEF$ tâm $O$, cạnh bằng $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Em hãy trình bày cách cắt mặt bánh thành các phần bằng nhau để chia đều cho: $6$ bạn; $12$ bạn; $4$ bạn.\n'
        '\\item Khi cắt bánh chia đều cho $6$ bạn dọc theo ba đường chéo chính $AD, BE, CF$, hãy tính tổng độ dài của cả ba đường cắt đó.\n'
        '\\item Để trang trí viền xung quanh $6$ cạnh mặt bánh, trung bình mỗi $1\\text{ cm}$ viền cần $%s\\text{ g}$ kem tươi. Tính tổng khối lượng kem tươi cần dùng để trang trí hết viền mặt bánh.\n'
        '\\end{enumEX}' % (a, tikz, kem_1cm)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cách cắt bánh chia đều:\\\\\n'
        '- \\textit{Chia cho $6$ bạn:} Cắt dọc theo ba đường chéo chính $AD, BE, CF$ đi qua tâm $O$, mặt bánh được chia thành $6$ miếng tam giác đều bằng nhau, mỗi bạn nhận $1$ miếng.\\\\\n'
        '- \\textit{Chia cho $12$ bạn:} Thực hiện cắt chia $6$ phần bằng nhau như trên, sau đó cắt đôi mỗi tam giác đều từ tâm $O$ tới trung điểm của cạnh lục giác tương ứng, ta được $12$ phần bằng nhau.\\\\\n'
        '- \\textit{Chia cho $4$ bạn:} Có thể chia mặt bánh thành $12$ phần bằng nhau như trên rồi chia cho mỗi bạn $3$ phần bằng nhau (hoặc qua tâm $O$ kẻ hai đường cắt vuông góc với nhau sao cho mỗi đường là một đường chéo chính và đường vuông góc với nó chia đôi mặt bánh, tạo $4$ góc $90^\\circ$ quanh $O$).\n'
        '\\item Mỗi đường chéo chính dài bằng $2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài ba đường cắt dọc theo ba đường chéo chính là: $3 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Chu vi viền mặt bánh hình lục giác đều là: $6 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng khối lượng kem tươi cần dùng để trang trí viền mặt bánh là: $%s \\cdot %s = %s\\text{ (g)}$.\n'
        '\\end{enumEX}' % (a, 2 * a, 2 * a, tong_cat, a, cv, cv, kem_1cm, tong_kem)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

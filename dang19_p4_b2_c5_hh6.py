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

def bt_dang19_p4_b2_c5_hh6(self):
    # Dạng 19: Bài toán thực tế sản xuất thiệp chúc mừng gấp cắt đối xứng tâm và tái chế giấy vụn (TikZ)
    a = random.choice([6, 8, 10])
    L = 2 * a
    u = random.choice([2, 3, 4])
    v = random.choice([1, 2, 3])
    while u == v:
        v = 1 if u != 1 else 2
    while u >= a:
        u = 2
    while v >= a:
        v = 1

    n_cards = random.choice([50, 80, 100, 120])
    s_sheet = L * L
    s_cut_one = 4 * u * v
    s_card = s_sheet - s_cut_one

    # Doi ra dm^2 cho gon (L^2 chia het cho 4, neu L*n_cards chia het cho 100)
    tot_card_cm2 = n_cards * s_card
    tot_waste_cm2 = n_cards * s_cut_one
    tot_card_dm2 = Decimal(tot_card_cm2) / Decimal(100)
    tot_waste_dm2 = Decimal(tot_waste_cm2) / Decimal(100)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(2.8,0)--(2.8,2.8)--(0,2.8)--cycle;\n'
        '\\fill[black!18] (1.6,2.8)--(2.8,2.8)--(2.8,2.0)--(1.6,2.0)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1.6,2.8)--(1.6,2.0)--(2.8,2.0);\n'
        '\\draw[line width=1.4pt] (0,0)--(0,2.8);\n'
        '\\draw[line width=1.4pt] (0,0)--(2.8,0);\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$O$};\n'
        '\\node at (2.2,2.4) {Bỏ};\n'
        '\\draw[<->, thin] (0,-0.35)--(2.8,-0.35) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (1.6,3.05)--(2.8,3.05) node[midway, above] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (3.05,2.0)--(3.05,2.8) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, u, v)
    )

    noidungcauhoi = (
        'Một xưởng thủ công sản xuất $%s$ tấm thiệp chúc mừng từ những tờ giấy bìa hình vuông cạnh $%s\\text{ cm}$ có tâm đối xứng $O$. Người thợ gấp đôi mỗi tờ bìa hai lần liên tiếp theo hai nếp gấp vuông góc tại $O$ để được hình vuông nhỏ cạnh $%s\\text{ cm}$, rồi cắt bỏ góc ngoài là hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ (phần tô màu trong hình vẽ) và mở ra thành tấm thiệp hình chữ thập. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao mỗi tấm thiệp mở ra luôn có tâm đối xứng $O$ và cho biết tấm thiệp có mấy trục đối xứng?\n'
        '\\item Tính tổng diện tích phần giấy bìa tạo thành $%s$ tấm thiệp và tổng diện tích giấy vụn cắt bỏ để tái chế (theo đơn vị $\\text{dm}^2$).\n'
        '\\end{enumEX}'
        % (n_cards, L, a, u, v, tikz, n_cards)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi mở tấm thiệp từ $4$ lớp giấy theo hai nếp gấp vuông góc tại $O$, bốn góc của tờ bìa vuông đều bị cắt mất bốn hình chữ nhật bằng nhau kích thước $%s\\text{ cm} \\times %s\\text{ cm}$.\\\\\n'
        'Vì phần cắt đối xứng hoàn toàn qua hai đường nếp gấp vuông góc nên hình mở ra có $2$ trục đối xứng là hai đường nếp gấp đó (do $%s \\neq %s$ nên hai đường chéo của hình vuông ban đầu không phải trục đối xứng), và giao điểm $O$ của hai trục vuông góc là tâm đối xứng của tấm thiệp.\n'
        '\\item Trên mỗi tấm thiệp:\\\\\n'
        '- Diện tích $4$ góc giấy vụn cắt bỏ là: $4 \\cdot (%s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Diện tích tờ bìa ban đầu là: $%s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Diện tích còn lại của $1$ tấm thiệp là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Với $%s$ tấm thiệp:\\\\\n'
        '- Tổng diện tích giấy bìa làm thiệp là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ (dm}^2\\text{)}$.\\\\\n'
        '- Tổng diện tích giấy vụn để tái chế là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ (dm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (u, v, u, v, u, v, s_cut_one, L, s_sheet, s_sheet, s_cut_one, s_card, n_cards, n_cards, s_card, tot_card_cm2, fmt_num(tot_card_dm2), n_cards, s_cut_one, tot_waste_cm2, fmt_num(tot_waste_dm2))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

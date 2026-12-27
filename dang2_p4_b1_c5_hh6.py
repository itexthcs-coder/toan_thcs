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

def bt_dang2_p4_b1_c5_hh6(self):
    # Dạng 2: Quy trình gấp đôi giấy cắt tam giác cân và gấp 4 cắt lỗ hình thoi (TikZ)
    a = random.choice([6, 8, 10])
    b = random.choice([8, 10, 12])
    while b == a:
        b = 12
    x = random.choice([2, 3])
    c_ben = random.choice([5, 6, 7])
    u = random.choice([1, 2])
    v = random.choice([2, 3])
    while u == v:
        v = 3

    dai = 2 * a
    cv_tgc = 2 * x + 2 * c_ben
    dt_to = dai * b
    dt_lo = 2 * u * v
    dt_con = dt_to - dt_lo

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.8pt, black!45] (0,0)--(1.8,0)--(1.8,2.6)--(0,2.6);\n'
        '\\draw[line width=1pt, dashed] (0,-0.3)--(0,2.9) node[above] {Nếp gấp $d$};\n'
        '\\draw[line width=1.1pt] (0,2.4)--(1.3,0.2)--(0,0.2);\n'
        '\\node[above right] at (0.65,1.3) {$%s\\text{ cm}$};\n'
        '\\node[below] at (0.7,0.2) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (c_ben, x)
    )

    noidungcauhoi = (
        'Cho một tờ giấy hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trình bày các bước gấp đôi tờ giấy theo trục đối xứng thẳng đứng (chia đôi cạnh $%s\\text{ cm}$) và cắt để thu được một hình tam giác cân có cạnh bên $%s\\text{ cm}$ và nửa đáy bằng $%s\\text{ cm}$ (như hình vẽ). Giải thích vì sao đường nếp gấp $d$ vuông góc với cạnh đáy của tam giác cân thu được.\n'
        '\\item Tính chu vi của hình tam giác cân vừa cắt được.\n'
        '\\item Nếu dùng một tờ giấy khác cùng kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, gấp đôi $2$ lần theo hai trục đối xứng vuông góc nhau rồi cắt bỏ ở góc chung hai nếp gấp một tam giác vuông có hai cạnh góc vuông bằng $%s\\text{ cm}$ và $%s\\text{ cm}$. Khi mở phẳng ra, lỗ cắt ở giữa là hình gì, có mấy trục đối xứng và diện tích phần giấy còn lại bằng bao nhiêu xăng-ti-mét vuông?\n'
        '\\end{enumEX}'
        % (dai, b, tikz, dai, c_ben, x, dai, b, u, v)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item \\textbf{Các bước thực hiện:}\\\\\n'
        '- Bước 1: Gấp đôi tờ giấy hình chữ nhật $%s\\text{ cm} \\times %s\\text{ cm}$ sao cho hai cạnh dài $%s\\text{ cm}$ trùng khít nhau, tạo nếp gấp $d$ ở chính giữa (mảnh giấy hai lớp có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$).\\\\\n'
        '- Bước 2: Kẻ một đường thẳng nối điểm cách chân nếp gấp $%s\\text{ cm}$ trên cạnh đáy dưới với một điểm trên nếp gấp $d$ sao cho đoạn xiên dài $%s\\text{ cm}$, rồi cắt dọc theo đoạn xiên và cạnh đáy đó.\\\\\n'
        '- Bước 3: Mở tờ giấy ra, ta thu được hình tam giác cân có trục đối xứng là nếp gấp $d$.\\\\\n'
        'Vì khi gấp theo $d$, hai nửa cạnh đáy chồng khít lên nhau tạo thành góc bẹt $180^\\circ$ bị $d$ chia đôi, nên mỗi góc tạo bởi $d$ và cạnh đáy bằng $\\dfrac{180^\\circ}{2} = 90^\\circ$, tức là $d$ vuông góc với cạnh đáy.\n'
        '\\item Cạnh đáy đầy đủ của tam giác cân là $2 \\cdot %s = %s\\text{ (cm)}$. Hai cạnh bên đều dài $%s\\text{ cm}$.\\\\\n'
        'Chu vi tam giác cân thu được là: $%s + 2 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Khi mở phẳng tờ giấy gấp đôi $2$ lần, bốn lớp tam giác vuông ghép lại ở tâm tạo thành một \\textbf{hình thoi} có hai đường chéo lần lượt là $2 \\cdot %s = %s\\text{ cm}$ và $2 \\cdot %s = %s\\text{ cm}$.\\\\\n'
        'Vì $%s \\neq %s$ và hai đường chéo nằm dọc theo hai trục đối xứng của tờ giấy hình chữ nhật nên tờ giấy sau khi cắt lỗ có đúng $2$ trục đối xứng.\\\\\n'
        'Diện tích tờ giấy ban đầu là $%s \\cdot %s = %s\\text{ cm}^2$. Diện tích lỗ cắt hình thoi là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.\\\\\n'
        'Diện tích phần giấy còn lại là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (dai, b, b, a, b, x, c_ben, x, 2 * x, c_ben, 2 * x, c_ben, cv_tgc, u, 2 * u, v, 2 * v, 2 * u, 2 * v, dai, b, dt_to, 2 * u, 2 * v, dt_lo, dt_to, dt_lo, dt_con)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

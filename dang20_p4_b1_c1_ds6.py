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


def bt_dang20_p4_b1_c1_ds6(self):
    # Hàng ghế A gồm 10 ghế từ 1 đến 10; ghế VIP là đoạn [v_start, v_end] (VD: 4..7 hoặc 3..8)
    v_start, v_end = random.choice([(4, 7), (3, 8), (4, 8)])
    gia_vip = random.choice([90, 100, 120])  # nghìn đồng
    V_list = list(range(v_start, v_end + 1))
    C_list = [2, 4, 6, 8, 10]
    VC_list = [x for x in V_list if x % 2 == 0]
    tong_tien = len(VC_list) * gia_vip

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\foreach \\i in {1,...,10} {\n'
        '  \\draw[line width=1pt] (\\i*0.9-0.8, 0) rectangle (\\i*0.9-0.1, 0.7);\n'
        '  \\node at (\\i*0.9-0.45, 0.35) {\\i};\n'
        '}\n'
        '\\node[left] at (0,0.35) {Hàng A:};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        """Trong một phòng chiếu phim, hàng ghế A có $10$ ghế được đánh số tự nhiên liên tiếp từ $1$ đến $10$ (như sơ đồ dưới đây). Các ghế từ số $%s$ đến số $%s$ được xếp vào tập hợp $V$ (ghế VIP có giá $%s$ nghìn đồng/ghế), và các ghế mang số chẵn xếp vào tập hợp $C$.
%s
\\begin{enumEX}[a)]{1}
\\item Viết hai tập hợp $V$ và $C$ bằng cách liệt kê các phần tử; mô tả lại tập hợp $V$ bằng cách nêu dấu hiệu đặc trưng.
\\item Tìm tập hợp $V \\cap C$ gồm các ghế VIP mang số chẵn. Nếu cả nhóm bạn đặt hết tất cả các ghế thuộc tập hợp $V \\cap C$ thì phải trả tất cả bao nhiêu nghìn đồng?
\\end{enumEX}"""
        % (str(v_start), str(v_end), str(gia_vip), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Viết hai tập hợp $V$ và $C$:
\\begin{itemize}
\\item Liệt kê $V = \\{%s\\}$ và $C = \\{%s\\}$.
\\item Mô tả tập hợp $V$ bằng cách nêu dấu hiệu đặc trưng: $V = \\{x \\in \\mathbb{N} \\mid %s \\le x \\le %s\\}$.
\\end{itemize}
\\item Tập hợp các ghế VIP mang số chẵn là giao của $V$ và $C$:\\\\
$V \\cap C = \\{%s\\}$, gồm $%s$ ghế.\\\\
Tổng số tiền nhóm bạn phải trả khi đặt hết các ghế thuộc $V \\cap C$ là:\\\\
$%s \\cdot %s = %s$ (nghìn đồng).
\\end{enumEX}"""
        % ('; '.join(str(v) for v in V_list), '; '.join(str(v) for v in C_list),
           str(v_start), str(v_end),
           '; '.join(str(v) for v in VC_list), str(len(VC_list)),
           str(len(VC_list)), str(gia_vip), str(tong_tien))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content

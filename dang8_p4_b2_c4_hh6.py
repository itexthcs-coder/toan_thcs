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

def bt_dang8_p4_b2_c4_hh6(self):
    L = random.choice([8, 10, 12, 14, 16])
    W = random.choice([4, 6])
    dt_hcn = L * W
    dt_ht = dt_hcn // 2
    dt_tg = dt_hcn // 8
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.2); \\coordinate (B) at (3.6,2.2);\n'
        '\\coordinate (C) at (3.6,0); \\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (1.8,2.2); \\coordinate (N) at (3.6,1.1);\n'
        '\\coordinate (P) at (1.8,0); \\coordinate (Q) at (0,1.1);\n'
        '\\coordinate (O) at (1.8,1.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt, dashed] (M)--(P) (Q)--(N);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$}; \\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$}; \\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = a\\text{ cm}, AD = b\\text{ cm}$. Lấy $M, N, P, Q$ lần lượt là điểm chính giữa của bốn cạnh $AB, BC, CD, DA$; vẽ hai đoạn thẳng $MP$ và $QN$ cắt nhau tại $O$ tạo thành hình thoi $MNPQ$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao diện tích của hình thoi $MNPQ$ luôn bằng một nửa diện tích hình chữ nhật $ABCD$ với mọi $a, b$.\n'
        '\\item Cho $a = %s\\text{ cm}$ và $b = %s\\text{ cm}$. Hãy tính diện tích hình chữ nhật $ABCD$, diện tích hình thoi $MNPQ$ và diện tích một hình tam giác ở góc (chẳng hạn $\\Delta AMQ$).\n'
        '\\item Lập bảng thống kê các kết quả tính được ở câu b).\n'
        '\\end{enumEX}' % (tikz, L, W)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai đường thẳng $MP$ và $QN$ chia hình chữ nhật $ABCD$ thành $4$ hình chữ nhật nhỏ bằng nhau: $AMOQ, MBNO, ONCP, QOPD$.\\\\\n'
        'Trong mỗi hình chữ nhật nhỏ (chẳng hạn $AMOQ$), đường chéo $MQ$ chia đôi thành hai tam giác vuông bằng nhau $\\Delta AMQ$ (nằm ngoài hình thoi) và $\\Delta OMQ$ (nằm trong hình thoi).\\\\\n'
        'Do đó tổng diện tích $4$ tam giác bên trong hình thoi đúng bằng tổng diện tích $4$ tam giác ở bốn góc bên ngoài, nên diện tích hình thoi $MNPQ$ luôn bằng một nửa diện tích hình chữ nhật $ABCD$.\n'
        '\\item Với $a = %s\\text{ cm}, b = %s\\text{ cm}$:\\\\\n'
        '- Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Diện tích hình thoi $MNPQ$ là: $%s : 2 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Vì $4$ tam giác vuông ở bốn góc bằng nhau và có tổng diện tích bằng $%s\\text{ cm}^2$ nên diện tích tam giác $AMQ$ là: $%s : 4 = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Bảng thống kê kết quả:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Hình & Hình chữ nhật $ABCD$ & Hình thoi $MNPQ$ & Tam giác $AMQ$ \\\\\n'
        '\\hline\n'
        'Diện tích ($\\text{cm}^2$) & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\end{enumEX}' % (L, W, L, W, dt_hcn, dt_hcn, dt_ht, dt_ht, dt_ht, dt_tg, dt_hcn, dt_ht, dt_tg)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

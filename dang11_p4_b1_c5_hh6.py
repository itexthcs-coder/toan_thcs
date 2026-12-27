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

def bt_dang11_p4_b1_c5_hh6(self):
    # Dạng 11: Chứng minh tính chất đối xứng và tỉ số diện tích trên ngôi sao sáu cánh đều (TikZ)
    t = random.choice([2, 3, 4, 5])
    a_str = str(t)
    s_1_x2 = random.choice([5, 7, 8, 9, 10])
    s_1 = Decimal(s_1_x2) / Decimal(2)
    s_6 = Decimal(6) * s_1
    s_12 = Decimal(12) * s_1
    canh_lon = 3 * t
    cv_sao = 12 * t

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (90:2.0);\n'
        '\\coordinate (B) at (30:2.0);\n'
        '\\coordinate (C) at (-30:2.0);\n'
        '\\coordinate (D) at (-90:2.0);\n'
        '\\coordinate (E) at (-150:2.0);\n'
        '\\coordinate (F) at (150:2.0);\n'
        '\\coordinate (M) at (60:1.155);\n'
        '\\coordinate (N) at (0:1.155);\n'
        '\\coordinate (P) at (-60:1.155);\n'
        '\\coordinate (Q) at (-120:1.155);\n'
        '\\coordinate (R) at (180:1.155);\n'
        '\\coordinate (S) at (120:1.155);\n'
        '\\draw[line width=1pt] (A)--(C)--(E)--cycle;\n'
        '\\draw[line width=1pt] (B)--(D)--(F)--cycle;\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[above left] {$F$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (Q) circle (1pt) node[below left] {$Q$};\n'
        '\\fill (R) circle (1pt) node[left] {$R$};\n'
        '\\fill (S) circle (1pt) node[above left] {$S$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình ngôi sao sáu cánh đều tạo bởi hai tam giác đều $ACE$ và $BDF$ bằng nhau chồng lên nhau, phần giao ở chính giữa là hình lục giác đều $MNPQRS$ cạnh $%s\\text{ cm}$ (như hình vẽ). Biết hình lục giác đều $MNPQRS$ được chia thành $6$ tam giác đều nhỏ bằng nhau cạnh $%s\\text{ cm}$, mỗi tam giác đều nhỏ đó có diện tích bằng $%s\\text{ cm}^2$ (bằng đúng diện tích mỗi cánh nhọn $AMS, BMN, CNP, DPQ, EQR, FRS$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy chỉ ra tất cả $6$ trục đối xứng của hình ngôi sao sáu cánh đều và giải thích vì sao hình lục giác đều $MNPQRS$ có chung cả $6$ trục đối xứng đó.\n'
        '\\item Tính độ dài cạnh $AC$ của tam giác đều lớn $ACE$ và chu vi đường viền ngoài của ngôi sao sáu cánh đều.\n'
        '\\item Tính diện tích phần lõi lục giác đều $MNPQRS$, tổng diện tích toàn bộ ngôi sao sáu cánh đều và cho biết diện tích ngôi sao gấp mấy lần diện tích phần lõi.\n'
        '\\end{enumEX}'
        % (a_str, a_str, fmt_num(s_1), tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ngôi sao sáu cánh đều có tất cả $6$ trục đối xứng gồm:\\\\- $3$ đường thẳng đi qua các cặp đỉnh nhọn đối diện: $AD$, $BE$, $CF$;\\\\- $3$ đường thẳng đi qua các cặp góc lõm đối diện: $MQ$, $NR$, $PS$.\\\\\n'
        'Với hình lục giác đều $MNPQRS$, ba đường thẳng $MQ, NR, PS$ chính là ba đường chéo chính, còn ba đường thẳng $AD, BE, CF$ đi qua trung điểm ba cặp cạnh đối diện $(MN, QR)$, $(NP, RS)$ và $(PQ, SM)$. Do đó $MNPQRS$ có chung cả $6$ trục đối xứng với ngôi sao.\n'
        '\\item Cạnh $AC$ của tam giác đều $ACE$ gồm ba đoạn bằng nhau là $AM$, $MN$ và $NC$, mỗi đoạn bằng cạnh của lục giác đều lõi là $%s\\text{ cm}$.\\\\\n'
        'Vậy $AC = 3 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Đường viền ngoài của ngôi sao gồm $12$ đoạn bằng nhau ($AM, MB, BN, NC, \\dots$), mỗi đoạn dài $%s\\text{ cm}$, nên chu vi viền ngoài ngôi sao là: $12 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Phần lõi $MNPQRS$ gồm $6$ tam giác đều nhỏ nên diện tích là: $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Toàn bộ ngôi sao gồm $6$ tam giác nhỏ ở lõi và $6$ tam giác nhỏ ở $6$ cánh nhọn, tức gồm $12$ tam giác nhỏ bằng nhau, nên diện tích bằng: $12 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tỉ số giữa diện tích ngôi sao và diện tích phần lõi là: $\\dfrac{%s}{%s} = 2$ (gấp $2$ lần).\n'
        '\\end{enumEX}'
        % (a_str, a_str, canh_lon, a_str, a_str, cv_sao, fmt_num(s_1), fmt_num(s_6), fmt_num(s_1), fmt_num(s_12), fmt_num(s_12), fmt_num(s_6))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

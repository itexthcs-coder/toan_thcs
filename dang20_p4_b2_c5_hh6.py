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

def bt_dang20_p4_b2_c5_hh6(self):
    # Dạng 20: Bài toán thực tế quy hoạch mảnh vườn hình bình hành thành 4 lô quanh giếng nước tâm đối xứng O (TikZ)
    a = random.choice([16, 20, 24, 28, 32])
    b = random.choice([12, 14, 16, 18])
    h = random.choice([10, 12, 14, 16])
    prod = random.choice([4, 5, 6])

    s_all = a * h
    s_one = s_all // 4
    fence_tot = 3 * a + 3 * b
    yield_one = s_one * prod

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (5.6,2.4);\n'
        '\\coordinate (A) at (1.2,2.4);\n'
        '\\coordinate (M) at (3.4,2.4);\n'
        '\\coordinate (N) at (2.2,0);\n'
        '\\coordinate (P) at (0.6,1.2);\n'
        '\\coordinate (Q) at (5.0,1.2);\n'
        '\\coordinate (O) at (2.8,1.2);\n'
        '\\fill[black!12] (A)--(M)--(O)--(P)--cycle;\n'
        '\\fill[black!12] (O)--(Q)--(C)--(N)--cycle;\n'
        '\\draw[line width=1.1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N) (P)--(Q);\n'
        '\\fill (O) circle (1.6pt) node[above right=1pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\fill (P) circle (1pt) node[left] {$P$};\n'
        '\\fill (Q) circle (1pt) node[right] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Bác Ba có một mảnh vườn hình bình hành $ABCD$ có cạnh $AB = %s\\text{ m}$, cạnh $AD = %s\\text{ m}$, chiều cao ứng với cạnh $AB$ bằng $%s\\text{ m}$ và đặt một giếng nước ở chính giữa tâm đối xứng $O$. Bác làm hai lối đi thẳng $MN$ (song song với $AD$) và $PQ$ (song song với $AB$) đều đi qua giếng $O$ để chia mảnh vườn thành $4$ lô trồng rau (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao cả $4$ lô đất thu được đều là hình bình hành bằng nhau và hai cặp lô đất đối diện nhau đối xứng qua giếng $O$.\n'
        '\\item Bác dự định rào xung quanh toàn bộ mảnh vườn $ABCD$ và làm rào ngăn dọc theo hai lối đi $MN, PQ$. Tính tổng chiều dài hàng rào cần làm và tính sản lượng rau thu hoạch được trên mỗi lô đất nhỏ, biết năng suất mỗi mét vuông đất đạt $%s\\text{ kg}$ rau.\n'
        '\\end{enumEX}'
        % (a, b, h, tikz, prod)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay mảnh vườn hình bình hành $ABCD$ một nửa vòng ($180^\\circ$) quanh tâm $O$: $A$ đổi chỗ cho $C$, $B$ đổi chỗ cho $D$, đường thẳng $MN$ qua $O$ song song $AD, BC$ biến thành chính nó nên $M$ đổi chỗ cho $N$ (trung điểm $AB$ và $CD$); đường thẳng $PQ$ qua $O$ song song $AB, CD$ biến thành chính nó nên $P$ đổi chỗ cho $Q$ (trung điểm $AD$ và $BC$).\\\\\n'
        'Do đó hai cặp lô đất đối diện ($AMOP$ với $OQCN$, và $MBQO$ với $OPDN$) đối xứng nhau qua tâm $O$, đồng thời mỗi lô đều có các cặp cạnh đối song song và kích thước bằng nhau (đáy $\\dfrac{%s}{2} = %s\\text{ m}$, cạnh bên $\\dfrac{%s}{2} = %s\\text{ m}$), tức $4$ lô đất là $4$ hình bình hành hoàn toàn bằng nhau.\n'
        '\\item Tổng chiều dài hàng rào gồm chu vi mảnh vườn $ABCD$ cộng với hai đoạn rào ngăn $MN = AD = %s\\text{ m}$ và $PQ = AB = %s\\text{ m}$:\\\\\n'
        '- Chu vi mảnh vườn $ABCD$ là: $2 \\cdot (%s + %s) = %s\\text{ (m)}$.\\\\\n'
        '- Tổng chiều dài hai rào ngăn là: $%s + %s = %s\\text{ (m)}$.\\\\\n'
        'Tổng chiều dài hàng rào cần làm là: $%s + %s = %s\\text{ (m)}$.\\\\\n'
        'Diện tích cả mảnh vườn hình bình hành $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích mỗi lô đất nhỏ là: $\\dfrac{%s}{4} = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Sản lượng rau thu hoạch được trên mỗi lô đất nhỏ là: $%s \\cdot %s = %s\\text{ (kg)}$.\n'
        '\\end{enumEX}'
        % (a, a // 2, b, b // 2, b, a, a, b, 2 * (a + b), b, a, a + b, 2 * (a + b), a + b, fence_tot, a, h, s_all, s_all, s_one, s_one, prod, yield_one)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang17_p4_b2_c5_hh6(self):
    # Dạng 17: Bài toán thực tế trang trí sân khấu chữ nhật qua đường dây đèn đi qua tâm O (TikZ)
    L = random.choice([10, 12, 14, 16])
    W = random.choice([6, 8])
    x = random.choice([2, 3, 4])
    m = random.choice([7, 8, 9, 10])
    while x >= L - 1:
        x = 2
    # m phai >= W vi duong xien MN >= chieu rong W
    while m < W:
        m = W + 1
    p_den = random.choice([40, 50, 60])
    q_tham = random.choice([80, 100, 120])

    s_rect = L * W
    s_half = s_rect // 2
    cost_den = m * p_den
    cost_tham = s_half * q_tham
    cost_tot = cost_den + cost_tham

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (4.4,2.4);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (1.3,2.4);\n'
        '\\coordinate (N) at (3.1,0);\n'
        '\\coordinate (O) at (2.2,1.2);\n'
        '\\fill[black!14] (A)--(M)--(N)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
        '\\draw[line width=1.4pt] (M)--(N);\n'
        '\\fill (O) circle (1.2pt) node[above right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Để trang trí một sân khấu hình chữ nhật $ABCD$ có chiều dài $AB = %s\\text{ m}$, chiều rộng $BC = %s\\text{ m}$ và tâm đối xứng $O$, ban tổ chức căng một dây đèn thẳng $MN$ dài $%s\\text{ m}$ đi qua tâm $O$, cắt cạnh $AB$ tại $M$ (với $AM = %s\\text{ m}$) và cắt cạnh $CD$ tại $N$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao $OM = ON$, $CN = AM$, và dây đèn $MN$ chia sân khấu thành hai phần $AMND$ và $CNMB$ có diện tích bằng nhau.\n'
        '\\item Người ta trải thảm phần hình thang $AMND$ với giá $%s$ nghìn đồng/$\\text{m}^2$ và lắp dây đèn $MN$ với giá $%s$ nghìn đồng/mét. Tính tổng chi phí trải thảm và lắp dây đèn (theo đơn vị nghìn đồng).\n'
        '\\end{enumEX}'
        % (L, W, m, x, tikz, q_tham, p_den)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay hình chữ nhật $ABCD$ một nửa vòng ($180^\\circ$) quanh tâm đối xứng $O$: đỉnh $A$ biến thành $C$, $B$ biến thành $D$, đường thẳng $MN$ đi qua $O$ biến thành chính nó nên giao điểm $M$ trên $AB$ biến thành giao điểm $N$ trên $CD$.\\\\\n'
        'Từ đó suy ra $OM = ON$, $CN = AM = %s\\text{ m}$, và hai phần sân khấu $AMND$ và $CNMB$ chồng khít lên nhau nên có diện tích bằng nhau.\n'
        '\\item Diện tích cả sân khấu hình chữ nhật $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích phần trải thảm $AMND$ bằng một nửa diện tích sân khấu: $S_{AMND} = \\dfrac{%s}{2} = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Chi phí trải thảm phần $AMND$ là: $%s \\cdot %s = %s$ (nghìn đồng).\\\\\n'
        'Chi phí lắp dây đèn $MN$ là: $%s \\cdot %s = %s$ (nghìn đồng).\\\\\n'
        'Tổng chi phí trang trí là: $%s + %s = %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
        % (x, L, W, s_rect, s_rect, s_half, s_half, q_tham, cost_tham, m, p_den, cost_den, cost_tham, cost_den, cost_tot)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

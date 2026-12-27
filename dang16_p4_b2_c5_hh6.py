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

def bt_dang16_p4_b2_c5_hh6(self):
    # Dạng 16: Bài toán thực tế làm khung cửa sổ chữ nhật kèm hình thoi và thanh chữ thập qua tâm O (TikZ)
    k = random.choice([10, 12, 15, 20])
    L = 8 * k
    W = 6 * k
    c_thoi = 5 * k
    len_bars = 2 * (L + W) + L + W + 4 * c_thoi
    s_rect = L * W
    s_thoi = s_rect // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.7);\n'
        '\\coordinate (B) at (4.0,2.7);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (2.0,2.7);\n'
        '\\coordinate (N) at (4.0,1.35);\n'
        '\\coordinate (P) at (2.0,0);\n'
        '\\coordinate (Q) at (0,1.35);\n'
        '\\coordinate (O) at (2.0,1.35);\n'
        '\\fill[black!10] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1.2pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle (M)--(P) (Q)--(N);\n'
        '\\fill (O) circle (1.2pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một người thợ làm một khung cửa sổ thoáng khí hình chữ nhật $ABCD$ có kích thước $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Để trang trí đối xứng, bác nối trung điểm bốn cạnh $M, N, P, Q$ để hàn một khung hình thoi có cạnh bằng $%s\\text{ cm}$ ở chính giữa và hàn thêm hai thanh sắt chữ thập $MP, NQ$ cắt nhau tại $O$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy giải thích vì sao hoa văn khung cửa sổ trên có tâm đối xứng là $O$ và chỉ ra các trục đối xứng của toàn bộ khung cửa sổ.\n'
        '\\item Tính tổng chiều dài thanh sắt cần dùng để uốn và hàn toàn bộ khung cửa sổ trên (bỏ qua phần mối hàn), đồng thời tính diện tích phần kính hình thoi $MNPQ$.\n'
        '\\end{enumEX}'
        % (L, W, c_thoi, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi quay khung cửa sổ một nửa vòng quanh tâm $O$, các đỉnh hình chữ nhật đổi chỗ theo cặp ($A \\leftrightarrow C$, $B \\leftrightarrow D$), các trung điểm cũng đổi chỗ theo cặp ($M \\leftrightarrow P$, $N \\leftrightarrow Q$), nên toàn bộ khung ngoài, hình thoi $MNPQ$ và hai thanh $MP, NQ$ đều chồng khít lên chính nó. Do đó $O$ là tâm đối xứng của cả khung cửa sổ.\\\\\n'
        'Toàn bộ khung cửa sổ có $2$ trục đối xứng là hai đường thẳng chứa hai thanh chữ thập $MP$ và $NQ$.\n'
        '\\item Tổng chiều dài thanh sắt cần dùng gồm chu vi khung chữ nhật $ABCD$, chu vi hình thoi $MNPQ$ và độ dài hai thanh $MP = %s\\text{ cm}$, $NQ = %s\\text{ cm}$:\\\\\n'
        '- Chu vi khung chữ nhật $ABCD$: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        '- Chu vi hình thoi $MNPQ$: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '- Tổng chiều dài hai thanh chữ thập: $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chiều dài thanh sắt là: $%s + %s + %s = %s\\text{ (cm)} = %s\\text{ m}$.\\\\\n'
        'Diện tích phần kính hình thoi $MNPQ$ là: $S_{MNPQ} = \\dfrac{MP \\cdot NQ}{2} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}'
        % (W, L, L, W, 2 * (L + W), c_thoi, 4 * c_thoi, W, L, L + W, 2 * (L + W), 4 * c_thoi, L + W, len_bars, fmt_num(Decimal(len_bars) / Decimal(100)), W, L, s_thoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

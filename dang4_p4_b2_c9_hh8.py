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
        s = f"{val:.6f}".rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return f"\\dfrac{{{val.numerator}}}{{{val.denominator}}}"
    return str(val)

def bt_dang4_p4_b2_c9_hh8(self):
    # Dạng 4: Trọng tâm tam giác kết hợp tỉ số đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 3)
        ab = 6 * k
        ac = 9 * k
        bc = 12 * k
        bp = 8 * k
        an = 6 * k
        mn = 8 * k
        nc = ac - an
        pc = bc - bp

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (6,0);
\\coordinate (A) at (1.8,3.2);
\\coordinate (D) at ($(B)!0.5!(C)$);
\\coordinate (G) at ($(A)!0.6667!(D)$);
\\coordinate (M) at ($(A)!0.6667!(B)$);
\\coordinate (N) at ($(A)!0.6667!(C)$);
\\coordinate (P) at ($(B)!0.6667!(C)$);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N) (N)--(P);
\\draw[line width=1pt, dashed] (A)--(D);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[below] {$D$};
\\fill (G) circle (1pt) node[above right] {$G$};
\\fill (M) circle (1pt) node[left] {$M$};
\\fill (N) circle (1pt) node[right] {$N$};
\\fill (P) circle (1pt) node[below] {$P$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ có trọng tâm $G$, độ dài các cạnh $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Qua $G$ kẻ đường thẳng song song với $BC$ cắt $AB, AC$ lần lượt tại $M, N$. Trên cạnh $BC$ lấy điểm $P$ sao cho $BP = %s\\text{ cm}$. %s
\\begin{enumEX}[a)]{1}
\\item Tính độ dài các đoạn thẳng $MN$ và $NC$.
\\item Chứng minh rằng $\\Delta NPC \\sim \\Delta ABC$ và tìm tỉ số đồng dạng.
\\end{enumEX}""" % (ab, ac, bc, bp, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Gọi $D$ là trung điểm của $BC$. Vì $G$ là trọng tâm của $\\Delta ABC$ nên $\\dfrac{AG}{AD} = \\dfrac{2}{3}$.\\\\
Xét $\\Delta ABC$ có $MN // BC$, suy ra $\\Delta AMN \\sim \\Delta ABC$ (g.g), do đó:\\\\
$\\dfrac{AM}{AB} = \\dfrac{AN}{AC} = \\dfrac{MN}{BC} = \\dfrac{AG}{AD} = \\dfrac{2}{3}$.\\\\
Từ đó tính được:\\\\
$MN = \\dfrac{2}{3}BC = \\dfrac{2}{3} \\cdot %s = %s\\text{ (cm)}$;\\\\
$AN = \\dfrac{2}{3}AC = \\dfrac{2}{3} \\cdot %s = %s\\text{ (cm)}$.\\\\
Suy ra $NC = AC - AN = %s - %s = %s\\text{ (cm)}$.
\\item Ta có $PC = BC - BP = %s - %s = %s\\text{ (cm)}$.\\\\
Xét $\\Delta NPC$ và $\\Delta ABC$, ta có:\\\\
$\\widehat{C}$ là góc chung;\\\\
$\\dfrac{NC}{AC} = \\dfrac{%s}{%s} = \\dfrac{1}{3}$ và $\\dfrac{PC}{BC} = \\dfrac{%s}{%s} = \\dfrac{1}{3}$, suy ra $\\dfrac{NC}{AC} = \\dfrac{PC}{BC}$.\\\\
Vậy $\\Delta NPC \\sim \\Delta ABC$ (c.g.c) theo tỉ số đồng dạng $k = \\dfrac{1}{3}$.\\\\
Bảng tổng hợp độ dài các đoạn thẳng:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Đoạn thẳng & $MN$ & $AN$ & $NC$ & $PC$ \\\\
\\hline
Độ dài ($\\text{cm}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}""" % (bc, mn, ac, an, ac, an, nc, bc, bp, pc, nc, ac, pc, bc, mn, an, nc, pc))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

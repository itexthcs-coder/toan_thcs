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

def bt_dang11_p4_b2_c9_hh8(self):
    # Dạng 11: Bài toán quỹ tích - điểm cố định trên tia phân giác góc xOy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(3, 9)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (X) at (5.5,0);
\\coordinate (Y) at (2.75,4.76);
\\coordinate (A) at (4.2,0);
\\coordinate (B) at (1.5,2.6);
\\coordinate (Z) at (4.5,2.6);
\\coordinate (M) at (intersection of A--B and O--Z);
\\coordinate (P) at (2.5,0);
\\coordinate (Q) at (1.25,2.165);
\\draw[line width=1pt] (O)--(X) node[below] {$x$} (O)--(Y) node[left] {$y$} (A)--(B);
\\draw[line width=1pt, dashed] (O)--(Z) node[right] {$z$} (M)--(P) (M)--(Q);
\\fill (O) circle (1pt) node[below left] {$O$};
\\fill (A) circle (1pt) node[below] {$A$};
\\fill (B) circle (1pt) node[above left] {$B$};
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (P) circle (1pt) node[below] {$P$};
\\fill (Q) circle (1pt) node[above left] {$Q$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho góc $xOy$ cố định. Trên tia $Ox$ lấy điểm $A$, trên tia $Oy$ lấy điểm $B$ sao cho tổng $\\dfrac{1}{OA} + \\dfrac{1}{OB} = \\dfrac{1}{%s}$. %s
\\begin{enumEX}[a)]{1}
\\item Gọi $M$ là giao điểm của đoạn thẳng $AB$ với tia phân giác $Oz$ của $\\widehat{xOy}$. Qua $M$ kẻ các đường thẳng song song với $Oy, Ox$ cắt $Ox, Oy$ lần lượt tại $P$ và $Q$. Chứng minh $OP = OQ$.
\\item Chứng minh rằng đường thẳng $AB$ luôn đi qua một điểm cố định khi $A, B$ di động trên $Ox, Oy$ thỏa mãn điều kiện trên.
\\end{enumEX}""" % (k, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì $MP // Oy$ và $MQ // Ox$ nên tứ giác $OPMQ$ là hình bình hành.\\\\
Mặt khác, đường chéo $OM$ là tia phân giác của $\\widehat{POQ}$ nên hình bình hành $OPMQ$ là hình thoi.\\\\
Do đó $OP = OQ = MP = MQ$.
\\item Xét $\\Delta OAB$ có $MP // OB$, suy ra $\\Delta AMP \\sim \\Delta ABO$ (g.g), do đó $\\dfrac{MP}{OB} = \\dfrac{AP}{OA}$.\\\\
Xét $\\Delta OAB$ có $MQ // OA$, suy ra $\\Delta BMQ \\sim \\Delta BAO$ (g.g), do đó $\\dfrac{MQ}{OA} = \\dfrac{BQ}{OB}$.\\\\
Cộng vế theo vế hai đẳng thức trên và lưu ý $MP = MQ = OP = OQ$, ta được:\\\\
$OP \\left(\\dfrac{1}{OA} + \\dfrac{1}{OB}\\right) = \\dfrac{AP}{OA} + \\dfrac{BQ}{OB} = \\dfrac{OA - OP}{OA} + \\dfrac{OB - OQ}{OB} = 1 - \\dfrac{OP}{OA} + 1 - \\dfrac{OP}{OB} = 2 - OP \\left(\\dfrac{1}{OA} + \\dfrac{1}{OB}\\right)$.\\\\
Suy ra $2OP \\left(\\dfrac{1}{OA} + \\dfrac{1}{OB}\\right) = 2 \\Rightarrow OP \\left(\\dfrac{1}{OA} + \\dfrac{1}{OB}\\right) = 1$.\\\\
Thay $\\dfrac{1}{OA} + \\dfrac{1}{OB} = \\dfrac{1}{%s}$, ta có $OP \\cdot \\dfrac{1}{%s} = 1 \\Rightarrow OP = %s$.\\\\
Vì góc $xOy$ cố định nên tia phân giác $Oz$ cố định, điểm $P$ trên $Ox$ cách $O$ một khoảng không đổi bằng $%s$ cố định, do đó hình thoi $OPMQ$ cố định và điểm $M$ cố định.\\\\
Vậy đường thẳng $AB$ luôn đi qua điểm $M$ cố định.
\\end{enumEX}""" % (k, k, k, k))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

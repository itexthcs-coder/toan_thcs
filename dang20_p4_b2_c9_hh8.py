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

def bt_dang20_p4_b2_c9_hh8(self):
    # Dạng 20: Bài toán thực tế - Thiết kế thanh giằng gia cố tay cần cầu tháp
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 2)
        ob = 12 * k
        sb = 15 * k
        so = 9 * k
        sm = 3 * k
        mn = Fraction(sm * ob, so)
        sn = Fraction(sm * sb, so)
        on = so - sn

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (-2.0,0);
\\coordinate (B) at (4.0,0);
\\coordinate (S) at (0,3.0);
\\coordinate (M) at ($(S)!0.2!(B)$);
\\coordinate (N) at (0,1.33);
\\draw[line width=1pt] (A)--(B) (S)--(O) (S)--(A) (S)--(B) (M)--(N);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[left] {$N$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Một cần cẩu tháp có tay cần nằm ngang $AB$ tựa tại điểm $O$ trên trục tháp thẳng đứng $SO$, với độ dài phần cần vươn $OB = %s\\text{ m}$ và dây cáp neo $SB = %s\\text{ m}$ ($SO \\perp OB$). Để gia cố độ cứng cho tay cần, kỹ sư lắp thêm một thanh giằng phụ $MN$ nối từ điểm $M$ trên dây cáp $SB$ (với $SM = %s\\text{ m}$) đến điểm $N$ trên trụ tháp $SO$ sao cho $\\widehat{SMN} = \\widehat{SBO}$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta SMN \\sim \\Delta SBO$.
\\item Tính độ dài thanh giằng $MN$ và khoảng cách từ điểm gắn $N$ đến điểm tựa $O$.
\\end{enumEX}""" % (ob, sb, sm, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta SMN$ và $\\Delta SBO$, ta có:\\\\
$\\widehat{S}$ là góc chung;\\\\
$\\widehat{SMN} = \\widehat{SBO}$ (theo giả thiết).\\\\
Vậy $\\Delta SMN \\sim \\Delta SBO$ (g.g).
\\item Áp dụng định lí Pythagore trong $\\Delta SOB$ vuông tại $O$, ta có:\\\\
$SO = \\sqrt{SB^2 - OB^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\text{ (m)}$.\\\\
Vì $\\Delta SMN \\sim \\Delta SBO$ (chứng minh trên) nên $\\dfrac{SM}{SO} = \\dfrac{SN}{SB} = \\dfrac{MN}{OB}$.\\\\
Thay số: $\\dfrac{%s}{%s} = \\dfrac{SN}{%s} = \\dfrac{MN}{%s} = \\dfrac{1}{3}$.\\\\
Suy ra:\\\\
$MN = \\dfrac{1}{3} \\cdot %s = %s\\text{ (m)}$;\\\\
$SN = \\dfrac{1}{3} \\cdot %s = %s\\text{ (m)}$.\\\\
Vì điểm $N$ nằm giữa $S$ và $O$ nên khoảng cách từ $N$ đến $O$ là:\\\\
$ON = SO - SN = %s - %s = %s\\text{ (m)}$.\\\\
Bảng tổng hợp kích thước thiết kế:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Bộ phận & Trụ $SO$ & Thanh giằng $MN$ & Đoạn $SN$ & Khoảng cách $ON$ \\\\
\\hline
Chiều dài ($\\text{m}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}""" % (sb, ob, sb*sb, ob*ob, so*so, so, sm, so, sb, ob, ob, fmt_num(mn), sb, fmt_num(sn), so, fmt_num(sn), fmt_num(on), so, fmt_num(mn), fmt_num(sn), fmt_num(on)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

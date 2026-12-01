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

def bt_dang17_p4_b2_c9_hh8(self):
    # Dạng 17: Bài toán thực tế - Thiết kế ngăn chứa đồ hình chữ nhật trong giá sách góc tường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = Decimal('1.2')
        ac = Decimal('1.6')
        ad_choices = [Decimal('0.3'), Decimal('0.45'), Decimal('0.6'), Decimal('0.75'), Decimal('0.9')]
        ad = random.choice(ad_choices)
        bd = ab - ad
        af = (bd * ac / ab).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (0,3.0);
\\coordinate (C) at (4.0,0);
\\coordinate (D) at (0,1.2);
\\coordinate (F) at (2.4,0);
\\coordinate (E) at (2.4,1.2);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E)--(F);
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[above left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[left] {$D$};
\\fill (E) circle (1pt) node[above right] {$E$};
\\fill (F) circle (1pt) node[below] {$F$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Một kiến trúc sư thiết kế một chiếc giá sách hình tam giác đặt vừa khít vào góc tường vuông góc tại $A$, tạo thành tam giác vuông $ABC$ có hai cạnh góc vuông $AB = %s\\text{ m}$ và $AC = %s\\text{ m}$. Người thợ mộc cần đóng một ngăn chứa đồ hình chữ nhật $ADEF$ nội tiếp trong tam giác đó (với $D \\in AB$, $F \\in AC$ và $E \\in BC$). %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta BDE \\sim \\Delta BAC$.
\\item Nếu đặt cạnh $AD = %s\\text{ m}$ thì chiều dài cạnh $AF$ của ngăn chứa đồ phải bằng bao nhiêu mét để đỉnh $E$ chạm đúng mép ngoài $BC$ của giá sách?
\\end{enumEX}""" % (fmt_num(ab), fmt_num(ac), tikz, fmt_num(ad)))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì $ADEF$ là hình chữ nhật nên $DE // AF$, hay $DE // AC$.\\\\
Xét $\\Delta BDE$ và $\\Delta BAC$, ta có:\\\\
$\\widehat{BDE} = \\widehat{BAC} = 90^\\circ$;\\\\
$\\widehat{B}$ là góc chung.\\\\
Vậy $\\Delta BDE \\sim \\Delta BAC$ (g.g).
\\item Ta có $BD = AB - AD = %s - %s = %s\\text{ (m)}$.\\\\
Vì $\\Delta BDE \\sim \\Delta BAC$ (chứng minh trên) nên $\\dfrac{BD}{BA} = \\dfrac{DE}{AC}$.\\\\
Thay số: $DE = \\dfrac{BD \\cdot AC}{BA} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\\\
Vì $ADEF$ là hình chữ nhật nên $AF = DE = %s\\text{ m}$.\\\\
Vậy chiều dài cạnh $AF$ của ngăn chứa đồ phải bằng $%s\\text{ m}$.
\\end{enumEX}""" % (fmt_num(ab), fmt_num(ad), fmt_num(bd), fmt_num(bd), fmt_num(ac), fmt_num(ab), fmt_num(af), fmt_num(af), fmt_num(af)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

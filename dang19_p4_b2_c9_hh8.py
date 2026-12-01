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

def bt_dang19_p4_b2_c9_hh8(self):
    # Dạng 19: Bài toán thực tế - Tính vùng điểm mù phía trước xe tải
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = Decimal('2.4')
        cf = Decimal('1.5')
        af = ab - cf
        fc = Decimal('1.8')
        db = (fc * ab / af).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        de_choices = [Decimal('2.0'), Decimal('2.4'), Decimal('3.0')]
        de = random.choice(de_choices)
        h_sight = (ab * de / db).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        h_child = Decimal('1.3')
        status = "nằm hoàn toàn trong vùng điểm mù" if h_child < h_sight else "không nằm hoàn toàn trong vùng điểm mù (tài xế có thể nhìn thấy phần đầu em nhỏ)"

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (A) at (0,2.4);
\\coordinate (F) at (0,1.5);
\\coordinate (C) at (1.8,1.5);
\\coordinate (D) at (4.8,0);
\\coordinate (E) at (2.4,0);
\\coordinate (G) at (2.4,1.2);
\\draw[line width=1pt] (B)--(D) (A)--(B) (A)--(D) (F)--(C) (E)--(G);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (F) circle (1pt) node[left] {$F$};
\\fill (C) circle (1pt) node[above right] {$C$};
\\fill (D) circle (1pt) node[below right] {$D$};
\\fill (E) circle (1pt) node[below] {$E$};
\\fill (G) circle (1pt) node[above right] {$G$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Một chiếc xe tải dừng trước vạch kẻ đường. Mắt tài xế tại điểm $A$ cao $AB = %s\\text{ m}$ so với mặt đường (với $B$ là hình chiếu của $A$ trên mặt đường). Tầm nhìn thấp nhất của tài xế bị che khuất bởi đầu xe tạo thành tia ngắm đi qua mép trên nắp ca-pô tại điểm $C$ cao $1,5\\text{ m}$ so với mặt đường và cách đoạn thẳng đứng $AB$ một khoảng $FC = %s\\text{ m}$ ($F \\in AB$, $FC \\perp AB$). Tia ngắm $AC$ chạm mặt đường tại điểm $D$ phía trước xe. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta AFC \\sim \\Delta ABD$ và tính khoảng cách $BD$ từ vị trí tài xế đến điểm $D$.
\\item Một em nhỏ cao $%s\\text{ m}$ đứng thẳng phía trước đầu xe tại vị trí $E$ thuộc đoạn $BD$ sao cho $DE = %s\\text{ m}$. Hỏi em nhỏ có nằm hoàn toàn trong vùng điểm mù (dưới tia ngắm $AD$) của tài xế hay không? Giải thích bằng tính toán.
\\end{enumEX}""" % (fmt_num(ab), fmt_num(fc), tikz, fmt_num(h_child), fmt_num(de)))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta AFC$ và $\\Delta ABD$, ta có:\\\\
$\\widehat{AFC} = \\widehat{ABD} = 90^\\circ$;\\\\
$\\widehat{A}$ là góc chung.\\\\
Vậy $\\Delta AFC \\sim \\Delta ABD$ (g.g), suy ra $\\dfrac{AF}{AB} = \\dfrac{FC}{BD}$.\\\\
Ta có $AF = AB - FB = %s - 1,5 = %s\\text{ (m)}$.\\\\
Thay số: $\\dfrac{%s}{%s} = \\dfrac{%s}{BD} \\Rightarrow BD = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.
\\item Gọi $G$ là giao điểm của đường thẳng đứng đi qua $E$ với tia ngắm $AD$.\\\\
Xét $\\Delta DEG$ và $\\Delta DBA$, ta có $\\widehat{DEG} = \\widehat{DBA} = 90^\\circ$ và $\\widehat{D}$ là góc chung, nên $\\Delta DEG \\sim \\Delta DBA$ (g.g).\\\\
Suy ra $\\dfrac{EG}{BA} = \\dfrac{DE}{DB} \\Rightarrow EG = \\dfrac{DE \\cdot BA}{DB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\\\
So sánh chiều cao của em nhỏ ($%s\\text{ m}$) với độ cao tia ngắm $EG = %s\\text{ m}$ tại vị trí $E$, vì $%s %s %s$ nên em nhỏ %s.
\\end{enumEX}""" % (fmt_num(ab), fmt_num(af), fmt_num(af), fmt_num(ab), fmt_num(fc), fmt_num(ab), fmt_num(fc), fmt_num(af), fmt_num(db), fmt_num(de), fmt_num(ab), fmt_num(db), fmt_num(h_sight), fmt_num(h_child), fmt_num(h_sight), fmt_num(h_child), "<" if h_child < h_sight else ">", fmt_num(h_sight), status))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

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

def bt_dang14_p4_b2_c9_hh8(self):
    # Dạng 14: Tam giác vuông, đường cao và tam giác đồng dạng g.g
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pairs = [(4, 9, 6), (9, 16, 12), (2, 8, 4), (3, 12, 6), (4, 16, 8), (1, 9, 3)]
        hb, hc, ah = random.choice(pairs)
        bc = hb + hc
        s_adhe = Fraction(ah**3, bc)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (5.2,0);
\\coordinate (A) at (1.6,2.4);
\\coordinate (H) at (1.6,0);
\\coordinate (D) at (0.49,0.74);
\\coordinate (E) at (2.71,1.66);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (H)--(D)--(E)--cycle;
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (H) circle (1pt) node[below] {$H$};
\\fill (D) circle (1pt) node[above left] {$D$};
\\fill (E) circle (1pt) node[above right] {$E$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$. Gọi $D, E$ lần lượt là hình chiếu vuông góc của $H$ trên $AB$ và $AC$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ADE \\sim \\Delta ACB$.
\\item Biết $HB = %s\\text{ cm}$, $HC = %s\\text{ cm}$. Tính diện tích tứ giác $ADHE$.
\\end{enumEX}""" % (tikz, hb, hc))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Tứ giác $ADHE$ có $\\widehat{DAE} = \\widehat{ADH} = \\widehat{AEH} = 90^\\circ$ nên $ADHE$ là hình chữ nhật.\\\\
Do đó $AH = DE$ và $\\widehat{ADE} = \\widehat{AHD}$ (tính chất hai đường chéo hình chữ nhật).\\\\
Mặt khác, trong $\\Delta AHB$ vuông tại $H$ và $\\Delta CAB$ vuông tại $A$, ta có $\\widehat{AHD} = \\widehat{ABH}$ (cùng phụ với $\\widehat{BHD}$), hay $\\widehat{ADE} = \\widehat{ACB}$.\\\\
Xét $\\Delta ADE$ và $\\Delta ACB$, ta có:\\\\
$\\widehat{A}$ là góc chung;\\\\
$\\widehat{ADE} = \\widehat{ACB}$ (chứng minh trên).\\\\
Vậy $\\Delta ADE \\sim \\Delta ACB$ (g.g).
\\item Xét $\\Delta HBA$ và $\\Delta HAC$, ta có $\\widehat{BHA} = \\widehat{AHC} = 90^\\circ$ và $\\widehat{HBA} = \\widehat{HAC}$ (cùng phụ với $\\widehat{C}$), nên $\\Delta HBA \\sim \\Delta HAC$ (g.g).\\\\
Suy ra $\\dfrac{HB}{HA} = \\dfrac{HA}{HC} \\Rightarrow AH^2 = HB \\cdot HC = %s \\cdot %s = %s \\Rightarrow AH = %s\\text{ (cm)}$.\\\\
Ta có $BC = HB + HC = %s + %s = %s\\text{ (cm)}$.\\\\
Tương tự trong các tam giác vuông $AHB, AHC$ có đường cao $HD, HE$, ta có $\\Delta ADH \\sim \\Delta AHB$ (g.g) $\\Rightarrow AD \\cdot AB = AH^2$ và $\\Delta AEH \\sim \\Delta AHC$ (g.g) $\\Rightarrow AE \\cdot AC = AH^2$.\\\\
Nhân vế theo vế hai đẳng thức trên: $(AD \\cdot AE) \\cdot (AB \\cdot AC) = AH^4$.\\\\
Mà $AB \\cdot AC = AH \\cdot BC$ (cùng bằng $2S_{\\Delta ABC}$), nên diện tích hình chữ nhật $ADHE$ là:\\\\
$S_{ADHE} = AD \\cdot AE = \\dfrac{AH^4}{AH \\cdot BC} = \\dfrac{AH^3}{BC} = \\dfrac{%s^3}{%s} = %s\\text{ (cm}^2\\text{)}$.\\\\
Bảng tổng hợp kết quả:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Đại lượng & $AH$ & $BC$ & $S_{ADHE}$ \\\\
\\hline
Giá trị & $%s\\text{ cm}$ & $%s\\text{ cm}$ & $%s\\text{ cm}^2$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}""" % (hb, hc, ah*ah, ah, hb, hc, bc, ah, bc, fmt_num(s_adhe), ah, bc, fmt_num(s_adhe)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content

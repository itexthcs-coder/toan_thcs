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
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang3_p4_b3_c9_hh8(self):
    # Dạng 3: Tính độ dài đường phân giác trong tam giác vuông kết hợp tam giác bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Bộ ba Pythagore (AB, AC, BC)
        k = random.choice([1, 2, 3])
        ab = 6 * k
        ac = 8 * k
        bc = 10 * k
        # BE = AB = 6k => EC = 4k. AD = DE = x, DC = 8k - x
        # x^2 + (4k)^2 = (8k - x)^2 => 16k^2 = 64k^2 - 16kx => x = 3k
        ec = bc - ab
        ad = 3 * k
        dc = ac - ad
        bd_sq = ab**2 + ad**2
        # bd = 3k * sqrt(5)
        bd_exact = '%s\\sqrt{5}' % (3 * k)
        bd_dec = str(Decimal(str(math.sqrt(bd_sq))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (D) at (1.5,0);\n'
            '\\coordinate (E) at (2.4,1.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (D)--(E);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Tia phân giác của góc $B$ cắt cạnh $AC$ tại điểm $D$. Kẻ $DE \\perp BC$ tại $E$.\\
a) Tính độ dài cạnh huyền $BC$ và đoạn thẳng $EC$.\\
b) Tính độ dài đoạn thẳng $AD$ và đường phân giác $BD$ (làm tròn độ dài $BD$ đến chữ số thập phân thứ hai).'''
            % (ab, ac)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $A$, ta có:\\
$BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $BC = %s\\text{ cm}$.\\
Xét hai tam giác vuông $\\triangle ABD$ ($\\widehat{BAD} = 90^\\circ$) và $\\triangle EBD$ ($\\widehat{BED} = 90^\\circ$), ta có:\\
- Cạnh huyền $BD$ chung;\\
- $\\widehat{ABD} = \\widehat{EBD}$ (vì $BD$ là tia phân giác của $\\widehat{ABC}$).\\
Do đó $\\triangle ABD = \\triangle EBD$ (cạnh huyền - góc nhọn).\\
Suy ra $BE = AB = %s\\text{ cm}$ và $DE = AD$.\\
Vì $E$ nằm giữa $B$ và $C$ nên $EC = BC - BE = %s - %s = %s\\text{ (cm)}$.
\\item Đặt $AD = x\\text{ (cm)}$ ($0 < x < %s$), suy ra $DE = x\\text{ (cm)}$ và $DC = AC - AD = %s - x\\text{ (cm)}$.\\
Áp dụng định lí Pythagore cho tam giác $DEC$ vuông tại $E$, ta có:\\
$DC^2 = DE^2 + EC^2$\\
$(%s - x)^2 = x^2 + %s^2$\\
$%s - %sx + x^2 = x^2 + %s$\\
$%sx = %s - %s = %s$\\
$x = \\dfrac{%s}{%s} = %s$.\\
Vậy $AD = %s\\text{ cm}$.\\
Áp dụng định lí Pythagore cho tam giác $ABD$ vuông tại $A$, ta có:\\
$BD^2 = AB^2 + AD^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $BD = \\sqrt{%s} = %s \\approx %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, ac, ab**2, ac**2, bc**2, bc,
                ab, bc, ab, ec,
                ac, ac,
                ac, ec,
                ac**2, 2*ac, ec**2,
                2*ac, ac**2, ec**2, ac**2 - ec**2,
                ac**2 - ec**2, 2*ac, ad,
                ad,
                ab, ad, ab**2, ad**2, bd_sq,
                bd_sq, bd_exact, bd_dec
            )
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content


if __name__ == '__main__':
    print(bt_dang3_p4_b3_c9_hh8(None))

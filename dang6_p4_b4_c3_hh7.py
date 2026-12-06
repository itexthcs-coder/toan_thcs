# -*- coding: utf-8 -*-
"""
Created on Sun Dec 06 15:33:00 2026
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
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def bt_dang6_p4_b4_c3_hh7(self):
    # Dạng 6: Đường thẳng qua đỉnh vuông góc với tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc = random.choice([40, 50, 60, 70, 80])
        nua_goc = goc // 2
        goc_phu = 90 - nua_goc
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (2.5, 0.8);\n"
            "\\coordinate (t) at (2.5, 3.5);\n"
            "\\coordinate (z) at (0, 0.8);\n"
            "\\coordinate (z1) at (5, 0.8);\n"
            "\\coordinate (x) at (0.8, 3.0);\n"
            "\\coordinate (y) at (4.2, 3.0);\n"
            "\\draw[line width=1pt] (z)--(z1) node[right] {$z'$};\n"
            "\\node[left] at (z) {$z$};\n"
            "\\draw[line width=1pt] (O)--(t) node[above] {$t$};\n"
            "\\draw[line width=1pt] (O)--(x) node[above left] {$x$};\n"
            "\\draw[line width=1pt] (O)--(y) node[above right] {$y$};\n"
            "\\draw[line width=1pt] (2.5, 1.05)--(2.25, 1.05)--(2.25, 0.8);\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho góc nhọn $\\widehat{xOy} = %s^\\circ$ có $Ot$ là tia phân giác. Qua $O$ kẻ đường thẳng $zz'$ vuông góc với tia $Ot$ sao cho tia $Ox$ nằm giữa hai tia $Oz$ và $Ot$, tia $Oy$ nằm giữa hai tia $Ot$ và $Oz'$ (như hình vẽ).\\\\
            a) Chứng minh rằng $\\widehat{zOx} = \\widehat{z'Oy}$.\\\\
            b) Tính số đo $\\widehat{zOx}$ và $\\widehat{z'Oy}$.%s'''
            % (goc, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $zz' \\perp Ot$ tại $O$ nên $\\widehat{zOt} = 90^\\circ$ và $\\widehat{z'Ot} = 90^\\circ$.\\\\
            Vì tia $Ox$ nằm giữa hai tia $Oz$ và $Ot$ nên: $\\widehat{zOx} + \\widehat{xOt} = \\widehat{zOt} = 90^\\circ \\Rightarrow \\widehat{zOx} = 90^\\circ - \\widehat{xOt}$ $(1)$.\\\\
            Vì tia $Oy$ nằm giữa hai tia $Ot$ và $Oz'$ nên: $\\widehat{z'Oy} + \\widehat{yOt} = \\widehat{z'Ot} = 90^\\circ \\Rightarrow \\widehat{z'Oy} = 90^\\circ - \\widehat{yOt}$ $(2)$.\\\\
            Mặt khác, $Ot$ là tia phân giác của $\\widehat{xOy}$ nên $\\widehat{xOt} = \\widehat{yOt}$ $(3)$.\\\\
            Từ $(1), (2), (3)$ suy ra $\\widehat{zOx} = \\widehat{z'Oy}$.
            \\item Ta có $\\widehat{xOt} = \\dfrac{1}{2}\\widehat{xOy} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
            Vậy $\\widehat{zOx} = \\widehat{z'Oy} = 90^\\circ - %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (goc, nua_goc, nua_goc, goc_phu)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang6_p4_b4_c3_hh7(None))

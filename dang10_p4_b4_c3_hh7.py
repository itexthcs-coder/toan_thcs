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

def bt_dang10_p4_b4_c3_hh7(self):
    # Dạng 10: Đường gấp khúc ziczac kẻ thêm đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gocA = random.choice([30, 35, 40, 45, 50])
        gocB = random.choice([100, 105, 110, 115, 120])
        gocD = random.choice([25, 30, 35, 40])
        goc_CBm = gocB - gocA
        goc_BCD = goc_CBm + gocD
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0, 3.2);\n"
            "\\coordinate (x) at (4.5, 3.2);\n"
            "\\coordinate (B) at (2.2, 2.0);\n"
            "\\coordinate (C) at (1.0, 0.8);\n"
            "\\coordinate (D) at (0, 0);\n"
            "\\coordinate (y) at (4.5, 0);\n"
            "\\draw[line width=1pt] (A)--(x) node[right] {$x$};\n"
            "\\draw[line width=1pt] (D)--(y) node[right] {$y$};\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D);\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[right] {$B$};\n"
            "\\fill (C) circle (1pt) node[left] {$C$};\n"
            "\\fill (D) circle (1pt) node[below left] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho hai tia $Ax$ và $Dy$ song song với nhau. Lấy hai điểm $B$ và $C$ nằm trong miền giữa hai tia $Ax, Dy$ sao cho $\\widehat{xAB} = %s^\\circ$, $\\widehat{ABC} = %s^\\circ$ và $\\widehat{CDy} = %s^\\circ$ (như hình vẽ).\\\\
            a) Kẻ tia $Bm$ song song với tia $Ax$ (tia $Bm$ nằm trong góc $\\widehat{ABC}$). Tính số đo $\\widehat{CBm}$.\\\\
            b) Kẻ tia $Cn$ song song với tia $Dy$ (tia $Cn$ nằm trong góc $\\widehat{BCD}$). Tính số đo $\\widehat{BCD}$.%s'''
            % (gocA, gocB, gocD, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $Bm // Ax$ nên hai góc so le trong tạo bởi đường thẳng $AB$ cắt hai đường thẳng song song $Ax$ và $Bm$ bằng nhau: $\\widehat{ABm} = \\widehat{xAB} = %s^\\circ$.\\\\
            Vì tia $Bm$ nằm trong góc $\\widehat{ABC}$ nên: $\\widehat{ABm} + \\widehat{CBm} = \\widehat{ABC}$.\\\\
            Suy ra $\\widehat{CBm} = \\widehat{ABC} - \\widehat{ABm} = %s^\\circ - %s^\\circ = %s^\\circ$.
            \\item Vì $Cn // Dy$ và $Bm // Ax$, mà $Ax // Dy$ nên $Bm // Cn$.\\\\
            - Vì $Bm // Cn$ nên cặp góc so le trong bằng nhau: $\\widehat{BCn} = \\widehat{CBm} = %s^\\circ$.\\\\
            - Vì $Cn // Dy$ nên cặp góc so le trong bằng nhau: $\\widehat{DCn} = \\widehat{CDy} = %s^\\circ$.\\\\
            Vì tia $Cn$ nằm trong góc $\\widehat{BCD}$ nên:\\\\
            $\\widehat{BCD} = \\widehat{BCn} + \\widehat{DCn} = %s^\\circ + %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (gocA, gocB, gocA, goc_CBm, goc_CBm, gocD, goc_CBm, gocD, goc_BCD)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang10_p4_b4_c3_hh7(None))

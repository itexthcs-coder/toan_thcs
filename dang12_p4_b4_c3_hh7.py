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

def bt_dang12_p4_b4_c3_hh7(self):
    # Dạng 12: Chứng minh vuông góc và song song thông qua tính góc kề nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_xOz = random.choice([25, 30, 35, 40, 45, 50])
        goc_xOy = 90 + goc_xOz
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (1.2, 2.0);\n"
            "\\coordinate (y) at (4.5, 2.0);\n"
            "\\coordinate (z) at (1.2, 3.8);\n"
            "\\coordinate (x) at (0.0, 3.4);\n"
            "\\coordinate (t) at (4.5, 0.2);\n"
            "\\draw[line width=1pt] (O)--(y) node[right] {$y$};\n"
            "\\draw[line width=1pt] (O)--(z) node[above] {$z$};\n"
            "\\draw[line width=1pt] (O)--(x) node[above left] {$x$};\n"
            "\\draw[line width=1pt] (y)--(t) node[below right] {$t$};\n"
            "\\draw[line width=1pt] (4.5, 1.75)--(4.25, 1.75)--(4.25, 2.0);\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\widehat{xOy} = %s^\\circ$. Trong góc $\\widehat{xOy}$ vẽ tia $Oz$ sao cho $\\widehat{xOz} = %s^\\circ$. Trên nửa mặt phẳng bờ $Oy$ không chứa tia $Ox$, vẽ tia $yt$ sao cho $\\widehat{Oyt} = 90^\\circ$ (như hình vẽ).\\\\
            a) Tính số đo $\\widehat{zOy}$ và chứng minh $Oz \\perp Oy$.\\\\
            b) Chứng minh rằng $Oz // yt$.%s'''
            % (goc_xOy, goc_xOz, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì tia $Oz$ nằm trong góc $\\widehat{xOy}$ nên: $\\widehat{xOz} + \\widehat{zOy} = \\widehat{xOy}$.\\\\
            Suy ra $\\widehat{zOy} = \\widehat{xOy} - \\widehat{xOz} = %s^\\circ - %s^\\circ = 90^\\circ$.\\\\
            Vì $\\widehat{zOy} = 90^\\circ$ nên $Oz \\perp Oy$.
            \\item Ta có $\\widehat{zOy} = 90^\\circ$ và $\\widehat{Oyt} = 90^\\circ$.\\\\
            Suy ra $\\widehat{zOy} = \\widehat{Oyt}$ (cùng bằng $90^\\circ$).\\\\
            Mà hai góc này nằm ở vị trí so le trong đối với hai đường thẳng $Oz$ và $yt$ bị cắt bởi đường thẳng $Oy$.\\\\
            Theo dấu hiệu nhận biết hai đường thẳng song song, suy ra $Oz // yt$.
            \\end{enumEX}'''
            % (goc_xOy, goc_xOz)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang12_p4_b4_c3_hh7(None))

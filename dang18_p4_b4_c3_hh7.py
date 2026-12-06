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

def bt_dang18_p4_b4_c3_hh7(self):
    # Dạng 18 (Thực tế): Lộ trình tàu thủy và góc phương vị
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_B = random.choice([40, 45, 50, 55, 60])
        goc_BCD = random.choice([75, 80, 85, 90, 95])
        goc_D = goc_BCD - goc_B
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0, 3.0);\n"
            "\\coordinate (B) at (2.8, 3.0);\n"
            "\\coordinate (x) at (4.8, 3.0);\n"
            "\\coordinate (C) at (1.5, 1.5);\n"
            "\\coordinate (D) at (3.2, 0.2);\n"
            "\\coordinate (y) at (0.5, 0.2);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D);\n"
            "\\draw[line width=1pt, dashed] (B)--(x) node[right] {$x$ (Đông)};\n"
            "\\draw[line width=1pt, dashed] (D)--(y) node[left] {$y$ (Tây)};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above] {$B$};\n"
            "\\fill (C) circle (1pt) node[left] {$C$};\n"
            "\\fill (D) circle (1pt) node[below right] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Một con tàu xuất phát từ cảng $A$ đi thẳng theo hướng Đông đến vị trí $B$. Tại $B$, tàu chuyển hướng rẽ sang hướng Tây Nam tạo với tia chỉ hướng Đông $Bx$ một góc $\\widehat{xBC} = %s^\\circ$ để đến đảo $C$. Từ đảo $C$, tàu tiếp tục rẽ sang hướng Đông Nam tạo với hướng đi cũ một góc $\\widehat{BCD} = %s^\\circ$ để đến trạm hải đăng $D$ (như hình vẽ). Biết rằng tia chỉ hướng Đông $Bx$ và tia chỉ hướng Tây $Dy$ nằm trên hai đường thẳng song song.\\\\
            a) Kẻ tia $Cz$ song song với $Bx$ (tia $Cz$ nằm trong góc $\\widehat{BCD}$). Tính số đo $\\widehat{BCz}$.\\\\
            b) Tính góc lệch $\\widehat{CDy}$ của hướng đi $CD$ so với hướng Tây $Dy$ tại trạm hải đăng $D$.%s'''
            % (goc_B, goc_BCD, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì tia $Cz // Bx$ nên đường thẳng $BC$ cắt hai đường thẳng song song $Bx$ và $Cz$ tạo thành cặp góc so le trong bằng nhau: $\\widehat{BCz} = \\widehat{xBC} = %s^\\circ$.
            \\item Vì tia $Cz$ nằm trong góc $\\widehat{BCD}$ nên: $\\widehat{BCz} + \\widehat{DCz} = \\widehat{BCD}$.\\\\
            Suy ra $\\widehat{DCz} = \\widehat{BCD} - \\widehat{BCz} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Mặt khác, vì $Cz // Bx$ và $Bx // Dy$ nên $Cz // Dy$.\\\\
            Đường thẳng $CD$ cắt hai đường thẳng song song $Cz$ và $Dy$ tạo thành cặp góc so le trong bằng nhau: $\\widehat{CDy} = \\widehat{DCz} = %s^\\circ$.\\\\
            Vậy góc lệch của hướng đi $CD$ so với hướng Tây tại $D$ bằng $%s^\\circ$.
            \\end{enumEX}'''
            % (goc_B, goc_BCD, goc_B, goc_D, goc_D, goc_D)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang18_p4_b4_c3_hh7(None))

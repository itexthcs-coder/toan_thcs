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

def bt_dang19_p4_b4_c3_hh7(self):
    # Dạng 19 (Thực tế): Kiểm tra độ thẳng đứng của tường bằng dây dọi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        chieu_rong = random.choice([120, 150, 180, 200, 240])
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (1.5, 0.5);\n"
            "\\coordinate (B) at (4.0, 0.5);\n"
            "\\coordinate (d1_top) at (1.5, 3.5);\n"
            "\\coordinate (d2_top) at (4.0, 3.5);\n"
            "\\draw[line width=1pt] (0.5, 0.5)--(5.0, 0.5) node[right] {$m$};\n"
            "\\draw[line width=1pt] (A)--(d1_top) node[above] {$d_1$};\n"
            "\\draw[line width=1pt] (B)--(d2_top) node[above] {$d_2$};\n"
            "\\draw[line width=1pt] (1.5, 0.75)--(1.75, 0.75)--(1.75, 0.5);\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Khi xây một bức tường gạch trên mặt nền ngang $m$, người thợ dùng dây dọi để kiểm tra và đảm bảo mép tường thứ nhất $d_1$ vuông góc với mặt nền $m$ tại $A$. Sau đó, người thợ đo chiều rộng bức tường (khoảng cách giữa hai mép tường $d_1$ và $d_2$) ở chân tường và đỉnh tường đều bằng $%s$ cm, từ đó khẳng định hai mép tường $d_1$ và $d_2$ song song với nhau (như hình vẽ).\\\\
            a) Viết giả thiết và kết luận của bài toán hình học mô tả tình huống trên bằng kí hiệu.\\\\
            b) Hãy dùng định lí đã học để giải thích vì sao người thợ có thể kết luận mép tường thứ hai $d_2$ cũng vuông góc với mặt nền $m$ tại $B$ mà không cần thả dây dọi lần nữa.%s'''
            % (chieu_rong, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Giả thiết và kết luận của bài toán được tóm tắt trong bảng sau:\\\\
            \\begin{tabular}{|l|l|}
            \\hline
            \\textbf{GT} & $d_1 \\perp m$ tại $A$; $d_1 // d_2$; $d_2$ cắt $m$ tại $B$ \\\\
            \\hline
            \\textbf{KL} & $d_2 \\perp m$ tại $B$ \\\\
            \\hline
            \\end{tabular}
            \\item Lập luận chứng minh:\\\\
            - Vì $d_1 \\perp m$ tại $A$ nên góc tạo bởi đường thẳng $d_1$ và đường thẳng $m$ bằng $90^\\circ$.\\\\
            - Vì $d_1 // d_2$ nên đường thẳng $m$ cắt hai đường thẳng song song $d_1$ và $d_2$ tạo thành cặp góc đồng vị bằng nhau.\\\\
            - Do đó góc đồng vị tại $B$ tạo bởi đường thẳng $d_2$ và đường thẳng $m$ cũng bằng $90^\\circ$.\\\\
            - Suy ra $d_2 \\perp m$ tại $B$ (hay mép tường thứ hai thẳng đứng vuông góc với mặt nền).
            \\end{enumEX}'''
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang19_p4_b4_c3_hh7(None))

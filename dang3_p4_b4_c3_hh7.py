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

def bt_dang3_p4_b4_c3_hh7(self):
    # Dạng 3: Hai góc nhọn có cạnh tương ứng song song và cùng chiều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc = random.choice([40, 45, 50, 55, 60, 65, 70])
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0, 0);\n"
            "\\coordinate (x) at (4.5, 0);\n"
            "\\coordinate (y) at (2.5, 3.2);\n"
            "\\coordinate (O1) at (1.8, 1.0);\n"
            "\\coordinate (x1) at (5.5, 1.0);\n"
            "\\coordinate (y1) at (3.8, 3.56);\n"
            "\\coordinate (M) at (intersection of O--y and O1--x1);\n"
            "\\draw[line width=1pt] (O)--(x) node[right] {$x$};\n"
            "\\draw[line width=1pt] (O)--(y) node[above] {$y$};\n"
            "\\draw[line width=1pt] (O1)--(x1) node[right] {$x'$};\n"
            "\\draw[line width=1pt] (O1)--(y1) node[above] {$y'$};\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\fill (O1) circle (1pt) node[below right] {$O'$};\n"
            "\\fill (M) circle (1pt) node[above left] {$M$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho góc nhọn $\\widehat{xOy} = %s^\\circ$ và góc nhọn $\\widehat{x'O'y'}$ sao cho tia $Ox$ song song và cùng chiều với tia $O'x'$, tia $Oy$ song song và cùng chiều với tia $O'y'$. Gọi $M$ là giao điểm của tia $Oy$ và tia $O'x'$ (như hình vẽ).\\\\
            a) Tính số đo $\\widehat{x'My}$.\\\\
            b) Chứng minh rằng $\\widehat{xOy} = \\widehat{x'O'y'}$ và nêu số đo của $\\widehat{x'O'y'}$.%s'''
            % (goc, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì tia $Ox$ song song với tia $O'x'$ nên hai đường thẳng chứa hai tia này song song với nhau.\\\\
            Đường thẳng $Oy$ cắt hai đường thẳng song song $Ox$ và $O'x'$ lần lượt tại $O$ và $M$.\\\\
            Do tia $Ox$ và tia $O'x'$ cùng chiều nên $\\widehat{xOy}$ và $\\widehat{x'My}$ là hai góc đồng vị.\\\\
            Theo tính chất hai đường thẳng song song, ta có: $\\widehat{x'My} = \\widehat{xOy} = %s^\\circ$.
            \\item Vì tia $Oy$ song song và cùng chiều với tia $O'y'$ nên đường thẳng $O'x'$ cắt hai đường thẳng song song $Oy$ và $O'y'$ tạo thành cặp góc đồng vị bằng nhau là $\\widehat{x'My}$ và $\\widehat{x'O'y'}$.\\\\
            Suy ra $\\widehat{x'O'y'} = \\widehat{x'My}$.\\\\
            Kết hợp với kết quả câu a), ta suy ra $\\widehat{x'O'y'} = \\widehat{xOy} = %s^\\circ$.
            \\end{enumEX}'''
            % (goc, goc)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang3_p4_b4_c3_hh7(None))

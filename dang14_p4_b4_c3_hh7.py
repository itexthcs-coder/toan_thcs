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

def bt_dang14_p4_b4_c3_hh7(self):
    # Dạng 14: Lập luận phản chứng chứng minh tính duy nhất của đường song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc = random.choice([50, 60, 70, 80, 100, 110])
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (M) at (2.0, 2.5);\n"
            "\\coordinate (N) at (1.2, 0.8);\n"
            "\\coordinate (c1) at (0, 0.8);\n"
            "\\coordinate (c2) at (5, 0.8);\n"
            "\\coordinate (a1) at (0, 2.5);\n"
            "\\coordinate (a2) at (5, 2.5);\n"
            "\\coordinate (b1) at (0, 1.9);\n"
            "\\coordinate (b2) at (5, 3.4);\n"
            "\\coordinate (d1) at (0.8, 0);\n"
            "\\coordinate (d2) at (2.6, 3.7);\n"
            "\\draw[line width=1pt] (c1)--(c2) node[right] {$c$};\n"
            "\\draw[line width=1pt] (a1)--(a2) node[right] {$a$};\n"
            "\\draw[line width=1pt, dashed] (b1)--(b2) node[right] {$b$};\n"
            "\\draw[line width=1pt] (d1)--(d2) node[above] {$d$};\n"
            "\\fill (M) circle (1pt) node[above left] {$M$};\n"
            "\\fill (N) circle (1pt) node[below right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho điểm $M$ nằm ngoài đường thẳng $c$. Giả sử qua $M$ có hai đường thẳng phân biệt $a$ và $b$ cùng song song với đường thẳng $c$. Kẻ đường thẳng $d$ đi qua $M$ và cắt $c$ tại $N$ sao cho góc đồng vị ở vị trí chuẩn tại $N$ bằng $%s^\\circ$ (như hình vẽ).\\\\
            a) Tính số đo góc đồng vị tại đỉnh $M$ tạo bởi đường thẳng $d$ với đường thẳng $a$ và đường thẳng $b$.\\\\
            b) Hãy dùng lập luận để chỉ ra điều vô lí và kết luận về số đường thẳng đi qua $M$ song song với $c$.%s'''
            % (goc, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $a // c$ nên đường thẳng $d$ cắt hai đường thẳng song song $a$ và $c$ tạo thành cặp góc đồng vị bằng nhau. Do đó góc đồng vị tại $M$ tạo bởi $d$ và $a$ bằng $%s^\\circ$.\\\\
            Tương tự, vì $b // c$ nên góc đồng vị tại $M$ tạo bởi $d$ và $b$ cũng bằng $%s^\\circ$.
            \\item Trên cùng một nửa mặt phẳng bờ là đường thẳng $d$, hai tia thuộc hai đường thẳng $a$ và $b$ cùng xuất phát từ điểm $M$ và cùng tạo với tia $MN$ một góc bằng $%s^\\circ$.\\\\
            Theo tính chất đặt góc trên nửa mặt phẳng, hai tia này phải trùng nhau, kéo theo hai đường thẳng $a$ và $b$ trùng nhau.\\\\
            Điều này mâu thuẫn với giả thiết $a$ và $b$ là hai đường thẳng phân biệt.\\\\
            Vậy qua điểm $M$ nằm ngoài đường thẳng $c$ chỉ có duy nhất một đường thẳng song song với $c$ (Tiên đề Euclid).
            \\end{enumEX}'''
            % (goc, goc, goc)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang14_p4_b4_c3_hh7(None))

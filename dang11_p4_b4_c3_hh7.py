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

def bt_dang11_p4_b4_c3_hh7(self):
    # Dạng 11: Tính số đo hai góc trong cùng phía từ hệ thức đại số để chứng minh song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4, 5])
        goc_nho = 180 // (k + 1)
        goc_lon = k * goc_nho
        hieu = goc_lon - goc_nho
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (M) at (2.2, 2.5);\n"
            "\\coordinate (N) at (1.5, 0.7);\n"
            "\\coordinate (u) at (0, 2.5);\n"
            "\\coordinate (v) at (4.5, 2.5);\n"
            "\\coordinate (z) at (0, 0.7);\n"
            "\\coordinate (t) at (4.5, 0.7);\n"
            "\\coordinate (x) at (2.8, 3.5);\n"
            "\\coordinate (y) at (1.0, -0.2);\n"
            "\\draw[line width=1pt] (u)--(v) node[right] {$v$};\n"
            "\\node[left] at (u) {$u$};\n"
            "\\draw[line width=1pt] (z)--(t) node[right] {$t$};\n"
            "\\node[left] at (z) {$z$};\n"
            "\\draw[line width=1pt] (y)--(x) node[above] {$x$};\n"
            "\\node[below] at (y) {$y$};\n"
            "\\fill (M) circle (1pt) node[above left] {$M$};\n"
            "\\fill (N) circle (1pt) node[below right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Đường thẳng $xy$ cắt hai đường thẳng $uv$ và $zt$ lần lượt tại $M$ và $N$ (như hình vẽ). Biết rằng hai góc trong cùng phía $\\widehat{uMN}$ và $\\widehat{zNM}$ thỏa mãn $\\widehat{uMN} = %s\\widehat{zNM}$ và $\\widehat{uMN} - \\widehat{zNM} = %s^\\circ$.\\\\
            a) Tính số đo $\\widehat{uMN}$ và $\\widehat{zNM}$.\\\\
            b) Chứng minh rằng $uv // zt$.%s'''
            % (k, hieu, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Thay $\\widehat{uMN} = %s\\widehat{zNM}$ vào hệ thức $\\widehat{uMN} - \\widehat{zNM} = %s^\\circ$, ta được:\\\\
            $%s\\widehat{zNM} - \\widehat{zNM} = %s^\\circ \\Rightarrow %s\\widehat{zNM} = %s^\\circ \\Rightarrow \\widehat{zNM} = %s^\\circ$.\\\\
            Từ đó suy ra: $\\widehat{uMN} = %s \\cdot %s^\\circ = %s^\\circ$.
            \\item Ta có $\\widehat{uMN}$ và $\\widehat{vMN}$ là hai góc kề bù nên:\\\\
            $\\widehat{vMN} = 180^\\circ - \\widehat{uMN} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Nhận thấy $\\widehat{vMN} = \\widehat{zNM} = %s^\\circ$, mà hai góc này nằm ở vị trí so le trong đối với hai đường thẳng $uv, zt$ bị cắt bởi đường thẳng $xy$.\\\\
            Theo dấu hiệu nhận biết hai đường thẳng song song, suy ra $uv // zt$.
            \\end{enumEX}'''
            % (k, hieu, k, hieu, k - 1, hieu, goc_nho, k, goc_nho, goc_lon, goc_lon, goc_nho, goc_nho)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang11_p4_b4_c3_hh7(None))

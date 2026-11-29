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

def bt_dang5_p4_b3_c9_hh8(self):
    # Dạng 5: Điểm M nằm trong hình chữ nhật - Chứng minh MA^2 + MC^2 = MB^2 + MD^2 và tính độ dài đoạn thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        valid_quads = [
            (3, 11, 7, 9),
            (2, 11, 5, 10),
            (6, 17, 10, 15),
            (8, 19, 13, 16),
            (3, 19, 9, 17)
        ]
        ma, mc, mb, md = random.choice(valid_quads)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (4.5,3);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (M) at (1.6,1.2);\n'
            '\\coordinate (H) at (0,1.2);\n'
            '\\coordinate (K) at (4.5,1.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (M)--(A) (M)--(B) (M)--(C) (M)--(D);\n'
            '\\draw[line width=1pt, dashed] (H)--(K);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (H) circle (1pt) node[left] {$H$};\n'
            '\\fill (K) circle (1pt) node[right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình chữ nhật $ABCD$ và một điểm $M$ bất kì nằm bên trong hình chữ nhật đó.\\
a) Qua $M$, kẻ đường thẳng song song với $AB$ cắt $AD$ và $BC$ lần lượt tại $H$ và $K$. Hãy chứng minh rằng $MA^2 + MC^2 = MB^2 + MD^2$.\\
b) Biết $MA = %s\\text{ cm}$, $MC = %s\\text{ cm}$ và $MB = %s\\text{ cm}$. Tính độ dài đoạn thẳng $MD$.'''
            % (ma, mc, mb)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $ABCD$ là hình chữ nhật và $HK // AB$ nên các tứ giác $ABKH$ và $CDHK$ đều là hình chữ nhật.\\
Do đó $AH = BK$, $HD = KC$ và $HK \\perp AD$, $HK \\perp BC$.\\
Áp dụng định lí Pythagore cho các tam giác vuông $\\triangle MHA$, $\\triangle MKC$, $\\triangle MKB$ và $\\triangle MHD$, ta có:\\
- $MA^2 = MH^2 + HA^2$\\
- $MC^2 = MK^2 + KC^2$\\
- $MB^2 = MK^2 + KB^2 = MK^2 + HA^2$\\
- $MD^2 = MH^2 + HD^2 = MH^2 + KC^2$\\
Từ đó suy ra:\\
$MA^2 + MC^2 = MH^2 + HA^2 + MK^2 + KC^2$\\
$MB^2 + MD^2 = MK^2 + HA^2 + MH^2 + KC^2$\\
Vậy $MA^2 + MC^2 = MB^2 + MD^2$ (điều phải chứng minh).
\\item Thay $MA = %s\\text{ cm}$, $MC = %s\\text{ cm}$ và $MB = %s\\text{ cm}$ vào đẳng thức trên, ta được:\\
$%s^2 + %s^2 = %s^2 + MD^2$\\
$%s + %s = %s + MD^2$\\
$%s = %s + MD^2$\\
$MD^2 = %s - %s = %s$.\\
Suy ra $MD = %s\\text{ cm}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ma, mc, mb,
                ma, mc, mb,
                ma**2, mc**2, mb**2,
                ma**2 + mc**2, mb**2,
                ma**2 + mc**2, mb**2, md**2,
                md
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
    print(bt_dang5_p4_b3_c9_hh8(None))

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

def bt_dang14_p4_b3_c9_hh8(self):
    # Dạng 14: Cực trị hình học - Tìm giá trị nhỏ nhất của đoạn thẳng nối tâm hai hình vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.choice([6, 8, 10, 12, 14, 16, 18, 20])
        half_ab = ab // 2
        # Khi M trùng trung điểm AB: AM = MB = half_ab => O1O2^2 = (half_ab/2)^2 + (half_ab/2)^2 = 2*(ab/4)^2 = ab^2 / 8
        # O1O2 min = ab * sqrt(2) / 4
        if ab % 4 == 0:
            k_min = ab // 4
            min_str = '%s\\sqrt{2}' % k_min if k_min > 1 else '\\sqrt{2}'
        else:
            k_min = ab // 2
            min_str = '\\dfrac{%s\\sqrt{2}}{2}' % k_min
        min_dec = str(Decimal(str(ab * math.sqrt(2) / 4)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (M) at (2,0);\n'
            '\\coordinate (B) at (5,0);\n'
            '\\coordinate (D) at (0,2);\n'
            '\\coordinate (C) at (2,2);\n'
            '\\coordinate (E) at (2,3);\n'
            '\\coordinate (F) at (5,3);\n'
            '\\coordinate (O1) at (1,1);\n'
            '\\coordinate (O2) at (3.5,1.5);\n'
            '\\coordinate (H) at (1,0);\n'
            '\\coordinate (K) at (3.5,0);\n'
            '\\coordinate (P) at (3.5,1);\n'
            '\\draw[line width=1pt] (A)--(B)--(F)--(E)--(M)--(D)--cycle (M)--(C);\n'
            '\\draw[line width=1pt, dashed] (A)--(C) (M)--(D) (M)--(F) (B)--(E) (O1)--(O2) (O1)--(H) (O2)--(K) (O1)--(P);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[above left] {$E$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\\fill (O1) circle (1pt) node[left] {$O_1$};\n'
            '\\fill (O2) circle (1pt) node[right] {$O_2$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho đoạn thẳng $AB = %s\\text{ cm}$ và một điểm $M$ di động trên đoạn thẳng $AB$ ($M$ khác $A$ và $B$). Trên cùng một nửa mặt phẳng bờ $AB$, dựng hai hình vuông $AMCD$ và $BMEF$ có tâm lần lượt là $O_1$ và $O_2$. Đặt $AM = x\\text{ (cm)}$ với $0 < x < %s$.\\
a) Biểu diễn bình phương độ dài đoạn thẳng $O_1O_2^2$ theo $x$.\\
b) Tìm vị trí của điểm $M$ trên đoạn thẳng $AB$ sao cho đoạn thẳng $O_1O_2$ có độ dài nhỏ nhất và tính giá trị nhỏ nhất đó (làm tròn đến chữ số thập phân thứ hai).'''
            % (ab, ab)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Gọi $H, K$ lần lượt là hình chiếu vuông góc của $O_1, O_2$ lên đường thẳng $AB$, và kẻ $O_1P \\perp O_2K$ tại $P$.\\
Vì $O_1$ là tâm hình vuông $AMCD$ cạnh $x$ nên $O_1H = HM = \\dfrac{x}{2}$.\\
Vì $O_2$ là tâm hình vuông $BMEF$ cạnh $MB = %s - x$ nên $O_2K = MK = \\dfrac{%s - x}{2}$.\\
Tứ giác $O_1HKP$ là hình chữ nhật nên:\\
- $O_1P = HK = HM + MK = \\dfrac{x}{2} + \\dfrac{%s - x}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- $O_2P = |O_2K - PK| = |O_2K - O_1H| = \\left|\\dfrac{%s - x}{2} - \\dfrac{x}{2}\\right| = |%s - x|$.\\
Áp dụng định lí Pythagore cho tam giác $O_1PO_2$ vuông tại $P$, ta có:\\
$O_1O_2^2 = O_1P^2 + O_2P^2 = %s^2 + (%s - x)^2 = %s + (x - %s)^2$.
\\item Vì $(x - %s)^2 \\ge 0$ với mọi $x$ nên:\\
$O_1O_2^2 = %s + (x - %s)^2 \\ge %s$.\\
Dấu bằng xảy ra khi và chỉ khi $x - %s = 0 \\Leftrightarrow x = %s$.\\
Vậy khi $M$ là trung điểm của đoạn thẳng $AB$ ($AM = %s\\text{ cm}$) thì đoạn thẳng $O_1O_2$ đạt giá trị nhỏ nhất bằng $\\sqrt{%s} = %s \\approx %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, ab,
                ab, ab, half_ab,
                ab, half_ab,
                half_ab, half_ab, half_ab**2, half_ab,
                half_ab,
                half_ab**2, half_ab, half_ab**2,
                half_ab, half_ab,
                half_ab, half_ab**2, min_str, min_dec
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
    print(bt_dang14_p4_b3_c9_hh8(None))

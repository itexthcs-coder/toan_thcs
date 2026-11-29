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

def bt_dang8_p4_b3_c9_hh8(self):
    # Dạng 8: Chứng minh và vận dụng tính chất đường trung tuyến ứng với cạnh huyền trong tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        triples = [(6, 8, 10), (10, 24, 26), (12, 16, 20), (16, 30, 34), (18, 24, 30), (14, 48, 50)]
        ab, ac, bc = random.choice(triples)
        am = bc // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,2.6);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (D) at (3.6,2.6);\n'
            '\\coordinate (M) at (1.8,1.3);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M);\n'
            '\\draw[line width=1pt, dashed] (B)--(D)--(C) (M)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), gọi $M$ là trung điểm của cạnh huyền $BC$. Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MD = MA$.\\
a) Chứng minh tứ giác $ABDC$ là hình chữ nhật, từ đó áp dụng định lí Pythagore để chứng minh $AM = \\dfrac{1}{2}BC$.\\
b) Áp dụng kết quả trên, hãy tính độ dài đường trung tuyến $AM$ khi biết $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$.'''
            % (ab, ac)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Tứ giác $ABDC$ có hai đường chéo $BC$ và $AD$ cắt nhau tại $M$.\\
Theo giả thiết, $M$ là trung điểm của $BC$ ($MB = MC$) và $MD = MA$ nên $M$ cũng là trung điểm của $AD$.\\
Do đó tứ giác $ABDC$ là hình bình hành.\\
Mặt khác, hình bình hành $ABDC$ có $\\widehat{BAC} = 90^\\circ$ nên $ABDC$ là hình chữ nhật.\\
Suy ra $CD = AB$, $BD = AC$ và $\\widehat{ACD} = 90^\\circ$.\\
Áp dụng định lí Pythagore cho hai tam giác vuông $\\triangle ABC$ ($\\widehat{BAC} = 90^\\circ$) và $\\triangle ACD$ ($\\widehat{ACD} = 90^\\circ$), ta có:\\
- $BC^2 = AB^2 + AC^2$\\
- $AD^2 = AC^2 + CD^2 = AC^2 + AB^2$\\
Suy ra $AD^2 = BC^2$, do đó $AD = BC$.\\
Mà $AM = \\dfrac{1}{2}AD$ nên $AM = \\dfrac{1}{2}BC$ (điều phải chứng minh).
\\item Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $A$, ta có:\\
$BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $BC = %s\\text{ cm}$.\\
Theo kết quả câu a, độ dài đường trung tuyến $AM$ là:\\
$AM = \\dfrac{1}{2}BC = \\dfrac{1}{2} \\cdot %s = %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ab, ac, ab**2, ac**2, bc**2,
                bc,
                bc, am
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
    print(bt_dang8_p4_b3_c9_hh8(None))

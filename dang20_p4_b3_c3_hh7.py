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
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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

def bt_dang20_p4_b3_c3_hh7(self):
    # Dạng 20: Ứng dụng thực tế - Định hướng la bàn trong dã ngoại
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_abc = randint(110, 140)
        goc_bcd = 180 - goc_abc
        
        bang_lo_trinh = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|l|l|}\n'
            '\\hline\n'
            '\\textbf{Chặng} & \\textbf{Đoạn đường} & \\textbf{Hướng di chuyển} \\\\ \\hline\n'
            '1 & Từ $A$ đến $B$ & Đi thẳng về hướng Đông \\\\ \hline\n'
            '2 & Từ $B$ đến $C$ & Rẽ tạo với hướng cũ một góc $\\widehat{ABC} = %s^\\circ$ \\\\ \hline\n'
            '3 & Từ $C$ theo tia $CD$ & Quay về hướng Tây sao cho $CD // AB$ \\\\ \hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % goc_abc
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4.5,0);\n'
            '\\coordinate (C) at (2.8,2.6);\n'
            '\\coordinate (D) at (0,2.6);\n'
            '\\coordinate (E) at (6,2.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D);\n'
            '\\draw[line width=1pt, dashed] (C)--(E);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above] {$C$};\n'
            '\\node[left] at (D) {$D$};\n'
            '\\node[right] at (E) {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Một nhóm học sinh đi dã ngoại thực hiện lộ trình di chuyển được mô tả trong bảng sau:\\*
%s\\*
'
            'Hỏi tại đỉnh đồi $C$, nhóm học sinh phải điều chỉnh hướng đi $CD$ tạo với lối đi $BC$ một góc $\\widehat{BCD}$ bằng bao nhiêu độ? (Xem hình minh họa).\\*
%s'''
            % (bang_lo_trinh, tikz_hinh)
        )
        
        loigiai = (
            '''Kéo dài tia đối của tia $CD$ về phía Đông được tia $CE$ (như hình vẽ).\\*
'
            'Vì $CD // AB$ nên đường thẳng $DE$ song song với đường thẳng $AB$.\\*
'
            'Suy ra $\\widehat{BCE} = \\widehat{ABC} = %s^\\circ$ (hai góc so le trong).\\*
'
            'Mặt khác, $\\widehat{BCD}$ và $\\widehat{BCE}$ là hai góc kề bù, do đó:\\*
'
            '$\\widehat{BCD} = 180^\\circ - \\widehat{BCE} = 180^\\circ - %s^\\circ = %s^\\circ$.\\*
'
            'Vậy tại đỉnh đồi $C$, nhóm học sinh phải điều chỉnh hướng đi lệch một góc $\\widehat{BCD} = %s^\\circ$.'''
            % (goc_abc, goc_abc, goc_bcd, goc_bcd)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content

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

def bt_dang17_p4_b3_c3_hh7(self):
    # Dạng 17: Ứng dụng thực tế - Quy hoạch giao thông đô thị
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_nhon = randint(52, 74)
        goc_tu = 180 - goc_nhon
        
        bang_mo_ta = (
            '\\begin{center}\n'
            '\\begin{tabular}{|l|c|}\n'
            '\\hline\n'
            '\\textbf{Thông số quy hoạch} & \\textbf{Ký hiệu / Giá trị} \\\\ \\hline\n'
            'Hai tuyến đường chính song song & Đại lộ Hòa Bình ($a$) $//$ Đại lộ Thống Nhất ($b$) \\\\ \hline\n'
            'Tuyến đường nhánh cắt ngang & Đường Hoa Sữa ($c$) \\\\ \hline\n'
            'Góc nhọn tại nút giao phía Bắc ($A$) & $\\widehat{xAB} = %s^\\circ$ \\\\ \hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % goc_nhon
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,3);\n'
            '\\coordinate (A2) at (6,3);\n'
            '\\coordinate (B1) at (0,0);\n'
            '\\coordinate (B2) at (6,0);\n'
            '\\coordinate (A) at (3.6,3);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\coordinate (C1) at (4.2,4.2);\n'
            '\\coordinate (C2) at (1.6,-1.2);\n'
            '\\draw[line width=1pt] (A1)--(A2) (B1)--(B2) (C1)--(C2);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\node[left] at (A1) {$a$};\n'
            '\\node[right] at (A2) {$x$};\n'
            '\\node[left] at (B1) {$b$};\n'
            '\\node[right] at (B2) {$y$};\n'
            '\\node[above] at (C1) {$c$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Trên bản đồ quy hoạch một khu đô thị, các thông số giao thông được cho trong bảng sau:\\*
%s\\*
'
            'Tại nút giao $B$ giữa đường Hoa Sữa và đại lộ Thống Nhất, kỹ sư cần đặt biển báo góc rẽ tù $\\widehat{ABy}$ (như hình vẽ). Hãy tính số đo góc rẽ $\\widehat{ABy}$.\\*
%s'''
            % (bang_mo_ta, tikz_hinh)
        )
        
        loigiai = (
            '''Vì đại lộ Hòa Bình ($a$) song song với đại lộ Thống Nhất ($b$) nên:\\*
'
            '$\\widehat{ABb} = \\widehat{xAB} = %s^\\circ$ (hai góc so le trong).\\*
'
            'Mặt khác, $\\widehat{ABb}$ và $\\widehat{ABy}$ là hai góc kề bù, do đó:\\*
'
            '$\\widehat{ABy} = 180^\\circ - \\widehat{ABb} = 180^\\circ - %s^\\circ = %s^\\circ$.\\*
'
            'Vậy góc rẽ tù tại nút giao $B$ bằng $%s^\\circ$.'''
            % (goc_nhon, goc_nhon, goc_tu, goc_tu)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content

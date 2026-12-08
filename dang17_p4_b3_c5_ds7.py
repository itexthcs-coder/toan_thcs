# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val)
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    return s.replace('.', ',')
def bt_dang17_p4_b3_c5_ds7(self):
    # Dạng 17: Vật lý thực nghiệm – Quá trình đun nóng và chuyển thể của nước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        t0 = choice([-12, -10, -8, -6])
        t1 = t0 // 2
        step_soi = choice([20, 25])
        t5 = step_soi
        t6 = 2 * step_soi
        t7 = 3 * step_soi
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Thời gian (phút) & $0$ & $2$ & $4$ & $6$ & $8$ & $10$ & $12$ & $14$ \\\\ \\hline\n'
            'Nhiệt độ ($^\\circ\\text{C}$) & $%s$ & $%s$ & $0$ & $0$ & $0$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (t0, t1, t5, t6, t7)
        
        def sy(v):
            return '%.2f' % (0.8 + 2.8 * (v - t0) / (t7 - t0))
        
        tikz_lg = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0.8) -- (7.6,0.8) node[below] {Thời gian (phút)};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[left] {Nhiệt độ ($^\\circ\\text{C}$)};\n'
            '\\foreach \\x/\\t in {0.5/0, 1.4/2, 2.3/4, 3.2/6, 4.1/8, 5.0/10, 5.9/12, 6.8/14}{\n'
            '  \\draw[line width=1pt] (\\x,0.88) -- (\\x,0.72) node[below] {$\\t$};\n'
            '}\n'
            '\\coordinate (P0) at (0.5,%s); \\coordinate (P1) at (1.4,%s);\n'
            '\\coordinate (P2) at (2.3,0.8); \\coordinate (P3) at (3.2,0.8);\n'
            '\\coordinate (P4) at (4.1,0.8); \\coordinate (P5) at (5.0,%s);\n'
            '\\coordinate (P6) at (5.9,%s); \\coordinate (P7) at (6.8,%s);\n'
            '\\draw[line width=1pt] (P0)--(P1)--(P2)--(P3)--(P4)--(P5)--(P6)--(P7);\n'
            '\\foreach \\p in {P0,P1,P2,P3,P4,P5,P6,P7}{ \\fill (\\p) circle (1pt); }\n'
            '\\node[left] at (P0) {$%s$}; \\node[below right] at (P1) {$%s$};\n'
            '\\node[above] at (P2) {$0$}; \\node[above] at (P3) {$0$}; \\node[above] at (P4) {$0$};\n'
            '\\node[above left] at (P5) {$%s$}; \\node[above left] at (P6) {$%s$}; \\node[above left] at (P7) {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (
            sy(t0), sy(t1), sy(t5), sy(t6), sy(t7),
            t0, t1, t5, t6, t7
        )
        
        noidungcauhoi = (
            '''Trong một thí nghiệm Vật lý, người ta đun nóng một lượng nước đá từ $%s^\\circ\\text{C}$ và ghi lại nhiệt độ sau mỗi $2$ phút như bảng sau:%s
\\begin{enumEX}[a)]{1}
\\item Vẽ biểu đồ đoạn thẳng biểu diễn sự thay đổi nhiệt độ của nước theo thời gian.
\\item Quan sát đoạn nằm ngang trên biểu đồ, hãy cho biết quá trình đó kéo dài trong bao lâu và giải thích hiện tượng vật lý đang xảy ra trong khoảng thời gian này.
\\end{enumEX}'''
            % (t0, bang)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Biểu đồ đoạn thẳng biểu diễn sự thay đổi nhiệt độ của nước theo thời gian:%s
\\item Trên biểu đồ, đoạn nằm ngang ở mức nhiệt độ $0^\\circ\\text{C}$ bắt đầu từ phút thứ $4$ đến phút thứ $8$.\\\\*
Quá trình này kéo dài trong: $8 - 4 = 4$ (phút).\\\\*
\\textbf{Giải thích hiện tượng vật lý:} Từ phút thứ $4$ đến phút thứ $8$ là quá trình nước đá đang nóng chảy ở $0^\\circ\\text{C}$. Trong suốt thời gian này, nhiệt lượng cung cấp được dùng để phá vỡ liên kết tinh thể giúp nước đá chuyển từ thể rắn sang thể lỏng nên nhiệt độ của khối chất không thay đổi.
\\end{enumEX}'''
            % tikz_lg
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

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
def bt_dang19_p4_b3_c5_ds7(self):
    # Dạng 19: Y tế & Sức khỏe học đường – Theo dõi chỉ số cận thị học sinh qua các cấp học
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p6 = randint(20, 26)
        d1 = randint(6, 8)
        d2 = d1 + randint(1, 2)
        d3 = d2 + randint(1, 2)
        p7 = p6 + d1
        p8 = p7 + d2
        p9 = p8 + d3
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Khối lớp & Lớp $6$ & Lớp $7$ & Lớp $8$ & Lớp $9$ \\\\ \\hline\n'
            'Tỉ lệ mắc tật khúc xạ ($\\%%$) & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (p6, p7, p8, p9)
        
        def sy(v):
            return '%.2f' % (0.5 + 3.0 * v / 60)
        
        tikz_lg = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Khối lớp};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.8) node[left] {Tỉ lệ ($\\%%$)};\n'
            '\\foreach \\x/\\lop in {1/Lớp $6$, 2.2/Lớp $7$, 3.4/Lớp $8$, 4.6/Lớp $9$}{\n'
            '  \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {\\lop};\n'
            '}\n'
            '\\coordinate (P6) at (1,%s);\n'
            '\\coordinate (P7) at (2.2,%s);\n'
            '\\coordinate (P8) at (3.4,%s);\n'
            '\\coordinate (P9) at (4.6,%s);\n'
            '\\draw[line width=1pt] (P6)--(P7)--(P8)--(P9);\n'
            '\\fill (P6) circle (1pt) node[above left] {$%s\\%%$};\n'
            '\\fill (P7) circle (1pt) node[above left] {$%s\\%%$};\n'
            '\\fill (P8) circle (1pt) node[above left] {$%s\\%%$};\n'
            '\\fill (P9) circle (1pt) node[above left] {$%s\\%%$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (sy(p6), sy(p7), sy(p8), sy(p9), p6, p7, p8, p9)
        
        noidungcauhoi = (
            '''Khảo sát tỉ lệ học sinh mắc tật khúc xạ (chủ yếu là cận thị) tại một cụm trường THCS qua các khối lớp thu được bảng số liệu sau:%s
\\begin{enumEX}[a)]{1}
\\item Vẽ biểu đồ đoạn thẳng biểu diễn tỉ lệ học sinh mắc tật khúc xạ từ lớp $6$ đến lớp $9$.
\\item Nhận xét về xu thế và tốc độ gia tăng tỉ lệ cận thị qua từng năm học, đồng thời đề xuất $2$ giải pháp thực tế giúp học sinh bảo vệ thị lực.
\\end{enumEX}'''
            % bang
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Biểu đồ đoạn thẳng biểu diễn tỉ lệ học sinh mắc tật khúc xạ từ lớp $6$ đến lớp $9$:%s
\\item Mức tăng tỉ lệ học sinh mắc tật khúc xạ qua từng năm học lần lượt là:\\\\*
- Từ lớp $6$ lên lớp $7$: $%s\\%% - %s\\%% = %s\\%%$;\\\\*
- Từ lớp $7$ lên lớp $8$: $%s\\%% - %s\\%% = %s\\%%$;\\\\*
- Từ lớp $8$ lên lớp $9$: $%s\\%% - %s\\%% = %s\\%%$.\\\\*
\\textbf{Nhận xét:} Tỉ lệ học sinh mắc tật khúc xạ tăng liên tục qua các khối lớp và tốc độ gia tăng ngày càng nhanh ở các lớp cuối cấp (thể hiện qua độ dốc của các đoạn thẳng trên biểu đồ ngày càng lớn).\\\\*
\\textbf{Giải pháp đề xuất:} (1) Đảm bảo đủ ánh sáng tự nhiên và đèn học đạt chuẩn tại góc học tập, giữ đúng khoảng cách từ mắt đến sách vở; (2) Hạn chế thời gian sử dụng điện thoại, máy tính ngoài giờ học và áp dụng quy tắc nghỉ ngơi mắt $20\\text{--}20\\text{--}20$ (sau $20$ phút nhìn gần, nhìn ra xa $20$ feet trong $20$ giây).
\\end{enumEX}'''
            % (
                tikz_lg,
                p7, p6, d1,
                p8, p7, d2,
                p9, p8, d3
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

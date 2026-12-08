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
def bt_dang9_p4_b3_c5_ds7(self):
    # Dạng 9: Chuyển đổi dữ liệu từ biểu đồ đoạn thẳng sang tỉ lệ cơ cấu (Kết hợp biểu đồ quạt tròn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = choice([
            (18, 24, 30, 48),
            (15, 20, 25, 30),
            (12, 18, 24, 36),
            (20, 25, 35, 40),
            (24, 30, 36, 60)
        ])
        n1, n2, n3, n4 = bo_so
        tong = n1 + n2 + n3 + n4
        goc = int(360 * n4 // tong)
        
        def sy(v):
            return '%.2f' % (0.5 + 3.0 * v / (n4 + 10))
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Năm học};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.8) node[left] {Số học sinh};\n'
            '\\foreach \\x/\\lbl in {1/Năm $1$, 2.2/Năm $2$, 3.4/Năm $3$, 4.6/Năm $4$}{\n'
            '  \\draw[line width=1pt] (\\x,0.08) -- (\\x,-0.08) node[below] {\\lbl};\n'
            '}\n'
            '\\coordinate (P1) at (1,%s);\n'
            '\\coordinate (P2) at (2.2,%s);\n'
            '\\coordinate (P3) at (3.4,%s);\n'
            '\\coordinate (P4) at (4.6,%s);\n'
            '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4);\n'
            '\\fill (P1) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P2) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P3) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P4) circle (1pt) node[above left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (sy(n1), sy(n2), sy(n3), sy(n4), n1, n2, n3, n4)
        
        noidungcauhoi = (
            '''Biểu đồ đoạn thẳng dưới đây cho biết số học sinh đạt giải Học sinh giỏi của một trường qua $4$ năm học: Năm thứ nhất $%s$ em, năm thứ hai $%s$ em, năm thứ ba $%s$ em, năm thứ tư $%s$ em.%s
Nếu chuyển dữ liệu sang biểu đồ hình quạt tròn để biểu diễn tỉ lệ đóng góp số học sinh giỏi của từng năm vào tổng số giải trong cả $4$ năm, hãy tính số đo góc ở tâm của hình quạt biểu diễn năm thứ tư.'''
            % (n1, n2, n3, n4, tikz)
        )
        
        loigiai = (
            '''Tổng số học sinh đạt giải Học sinh giỏi của trường trong cả $4$ năm học là:\\\\*
$%s + %s + %s + %s = %s$ (học sinh).\\\\*
Tỉ lệ số học sinh đạt giải của năm thứ tư so với tổng số giải trong cả $4$ năm là:\\\\*
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\*
Số đo góc ở tâm của hình quạt tròn biểu diễn năm thứ tư là:\\\\*
$360^\\circ \\cdot \\dfrac{%s}{%s} = %s^\\circ$.'''
            % (
                n1, n2, n3, n4, tong,
                n4, tong, frac(n4, tong).numerator, frac(n4, tong).denominator,
                frac(n4, tong).numerator, frac(n4, tong).denominator, goc
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

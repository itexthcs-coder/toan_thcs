# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 13:10:00 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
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
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang16_p3_b4_c3_ds6(self):
    c10 = random.randint(1, 3)
    c7 = random.randint(1, 3)
    c3 = random.randint(1, 2)
    cm1 = random.randint(1, 3)
    cm3 = random.randint(1, 3)
    ans = c10 * 10 + c7 * 7 + c3 * 3 + cm1 * (-1) + cm3 * (-3)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) circle (2.5);\n"
        "\\draw[line width=1pt] (0,0) circle (2.0);\n"
        "\\draw[line width=1pt] (0,0) circle (1.5);\n"
        "\\draw[line width=1pt] (0,0) circle (1.0);\n"
        "\\draw[line width=1pt] (0,0) circle (0.5);\n"
        "\\node at (0,0) {$10$};\n"
        "\\node at (0,-0.75) {$7$};\n"
        "\\node at (0,-1.25) {$3$};\n"
        "\\node at (0,-1.75) {$-1$};\n"
        "\\node at (0,-2.25) {$-3$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )
    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Vòng điểm} & $10$ & $7$ & $3$ & $-1$ & $-3$ \\\\\n"
        "\\hline\n"
        "\\textbf{Số lần trúng} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (c10, c7, c3, cm1, cm3)
    )
    noidungcauhoi = "Bạn Hùng chơi ném tiêu vào bia gồm năm vòng $10; 7; 3; -1; -3$ điểm như hình vẽ dưới đây:\n" + tikz + "Kết quả ném tiêu của Hùng được ghi lại trong bảng sau:\n" + tbl + "Hỏi bạn Hùng đạt được tổng cộng bao nhiêu điểm?"
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Tổng số điểm của bạn Hùng là:\\\\"
        "$%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s + %s + %s + (%s) + (%s) = %s$ (điểm)."
        % (c10, c7, c3, cm1, cm3, c10 * 10, c7 * 7, c3 * 3, -cm1, -3 * cm3, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

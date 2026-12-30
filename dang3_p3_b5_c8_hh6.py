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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang3_p3_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'G'], 7)
    pA, pB, pC = pts[0], pts[1], pts[2]
    k = random.choice([2, 3, 4, 5])
    # Total angles (including straight angles) at vertices A, B, C, and k interior points on BC
    ang_A = (k + 2) * (k + 1) // 2
    tot = ang_A + 2 + 3 * k
    kq_str = str(tot)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.8,2.6);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (M1) at (1.4,0);\n'
        '\\coordinate (M2) at (3.0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M1);\n'
        '\\draw[line width=1pt] (A)--(M2);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (M1) circle (1pt) node[below] {$M_1$};\n'
        '\\fill (M2) circle (1pt) node[below] {$M_2$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC)
    if k == 2:
        fig_txt = 'Cho tam giác $%s%s%s$ với hai điểm $M_1, M_2$ nằm giữa $%s$ và $%s$, nối $%sM_1, %sM_2$ (như hình vẽ).\\\\\n%s' % (pA, pB, pC, pB, pC, pA, pA, tikz)
    else:
        fig_txt = 'Cho tam giác $%s%s%s$. Lấy $%d$ điểm phân biệt $M_1, M_2, \\ldots, M_%d$ nằm giữa $%s$ và $%s$, rồi nối $%s$ với từng điểm trong $%d$ điểm đó (minh họa trường hợp $2$ điểm như hình vẽ).\\\\\n%s' % (pA, pB, pC, k, k, pB, pC, pA, k, tikz)
    noidungcauhoi = ('%sKể cả góc bẹt, trên hình vẽ có tất cả bao nhiêu góc tạo bởi các đoạn thẳng có đỉnh là một trong các điểm $%s, %s, %s$ và $%d$ điểm nằm giữa trên cạnh $%s%s$?' % (fig_txt, pA, pB, pC, k, pB, pC))
    loigiai = ('- Tại đỉnh $%s$ có $%d + 2 = %d$ đoạn thẳng (tia) xuất phát, tạo thành: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\n- Tại mỗi đỉnh $%s$ và $%s$, chỉ có $2$ cạnh xuất phát nên mỗi đỉnh có $1$ góc (tổng $2$ góc).\\\\\n- Tại mỗi điểm trong $%d$ điểm nằm giữa $%s$ và $%s$, có $3$ tia xuất phát tạo thành $\\dfrac{3 \\cdot 2}{2} = 3$ góc (gồm $2$ góc nhỏ và $1$ góc bẹt), nên $%d$ điểm có $3 \\cdot %d = %d$ (góc).\\\\\nVậy tổng số góc có trên hình là: $%d + 2 + %d = %d$ (góc).' % (pA, k, k + 2, k + 2, k + 1, ang_A, pB, pC, k, pB, pC, k, k, 3 * k, ang_A, 3 * k, tot))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

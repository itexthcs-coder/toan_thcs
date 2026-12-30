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


def bt_dang6_p3_b5_c8_hh6(self):
    pts = random.sample(['M', 'P', 'Q', 'K'], 1)
    pM = pts[0]
    n = random.choice([3, 4, 5, 6])
    ang_M = n * (n - 1) // 2
    non_str_line = 2 * n
    tot_non_str = ang_M + non_str_line
    kq_str = str(tot_non_str)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (2.8,2.2);\n'
        '\\draw[line width=1pt] (0,0)--(5.6,0);\n'
        '\\foreach \\x/\\lbl in {1.2/A_1, 2.6/A_2, 4.4/A_3} {\n'
        '  \\draw[line width=1pt] (M)--(\\x,0);\n'
        '  \\fill (\\x,0) circle (1pt) node[below] {$\\lbl$};\n'
        '}\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (5.6,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % pM
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy $%d$ điểm phân biệt $A_1, A_2, \\ldots, A_%d$ và lấy điểm $%s$ nằm ngoài đường thẳng $xy$. Nối $%s$ với tất cả $%d$ điểm đó (minh họa trường hợp $3$ điểm như hình vẽ).\\\\\n%sKhông kể góc bẹt, có tất cả bao nhiêu góc có đỉnh là một trong $%d$ điểm $%s, A_1, \\ldots, A_%d$?' % (n, n, pM, pM, n, tikz, n + 1, pM, n))
    loigiai = ('- Tại đỉnh $%s$ có $%d$ tia $%sA_1, \\ldots, %sA_%d$ (không có hai tia đối nhau), tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ góc không phải góc bẹt.\\\\\n- Tại mỗi điểm $A_i$ ($i = 1, \\ldots, %d$) trên đường thẳng $xy$, có $3$ tia là $A_ix, A_iy, A_i%s$ tạo thành $3$ góc trong đó có $1$ góc bẹt ($\\widehat{xA_iy}$) và $2$ góc không phải góc bẹt ($\\widehat{xA_i%s}, \\widehat{%sA_iy}$). Vậy tại $%d$ điểm trên $xy$ có $2 \\cdot %d = %d$ góc không phải góc bẹt.\\\\\nTổng số góc không phải góc bẹt là: $%d + %d = %d$ (góc).' % (pM, n, pM, pM, n, n, n - 1, ang_M, n, pM, pM, pM, n, n, non_str_line, ang_M, non_str_line, tot_non_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

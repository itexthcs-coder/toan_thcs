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


def bt_dang13_p3_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'O'], 5)
    pA, pB, pC, pD, pO = pts
    mode = random.choice([1, 2])
    if mode == 1:
        # Rectangle with diagonals AC, BD and midline MN passing through O (6 rays at O => 15 total, 3 straight => 12 non-straight)
        rays = 6
        str_cnt = 3
        tot = 15
        non_str = 12
        extra_txt = 'và đoạn thẳng $MN$ nối trung điểm hai cạnh đối $%s%s$ và $%s%s$ đi qua $%s$' % (pA, pD, pB, pC, pO)
        mid_cmd = '\\draw[line width=1pt] (2.1,2.4)--(2.1,0);\\fill (2.1,2.4) circle (1pt) node[above] {$M$};\\fill (2.1,0) circle (1pt) node[below] {$N$};'
    else:
        # Rectangle with AC, BD and BOTH midlines MN, PQ through O (8 rays at O => 28 total, 4 straight => 24 non-straight)
        rays = 8
        str_cnt = 4
        tot = 28
        non_str = 24
        extra_txt = 'và hai đoạn thẳng $MN, PQ$ lần lượt nối trung điểm các cạnh đối, cùng đi qua $%s$' % pO
        mid_cmd = '\\draw[line width=1pt] (2.1,2.4)--(2.1,0);\\draw[line width=1pt] (0,1.2)--(4.2,1.2);\\fill (2.1,2.4) circle (1pt) node[above] {$M$};\\fill (2.1,0) circle (1pt) node[below] {$N$};\\fill (0,1.2) circle (1pt) node[left] {$P$};\\fill (4.2,1.2) circle (1pt) node[right] {$Q$};'
    ask_non = random.choice([True, False])
    if ask_non:
        kq_str = str(non_str)
        ask_txt = 'góc \\textbf{không phải} góc bẹt'
        end_txt = 'Vì có $%d$ góc bẹt tại $%s$ nên số góc không phải góc bẹt là: $%d - %d = %d$ (góc).' % (str_cnt, pO, tot, str_cnt, non_str)
    else:
        kq_str = str(tot)
        ask_txt = 'góc (kể cả góc bẹt)'
        end_txt = 'Vậy có tất cả $%d$ góc có đỉnh $%s$.' % (tot, pO)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (4.2,2.4);\n'
        '\\coordinate (O) at (2.1,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(D);\n'
        '%s\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (O) circle (1.2pt);\n'
        '\\node at (2.28,1.56) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (mid_cmd, pA, pB, pC, pD, pO)
    noidungcauhoi = ('Quan sát hình chữ nhật $%s%s%s%s$ có hai đường chéo cắt nhau tại $%s$ %s (như hình vẽ).\\\\\n%sHỏi tại đỉnh $%s$ có tất cả bao nhiêu %s?' % (pA, pB, pC, pD, pO, extra_txt, tikz, pO, ask_txt))
    loigiai = ('Tại giao điểm $%s$ có tất cả $%d$ tia phân biệt xuất phát (gồm $%d$ cặp tia đối nhau).\\\\\nTổng số góc (kể cả góc bẹt) có đỉnh $%s$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\n%s' % (pO, rays, str_cnt, pO, rays, rays - 1, tot, end_txt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang8_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 5)
    pA, pB, pC, pD, pS = pts
    pO = 'O'
    # Exact non-parallel quad ABCD with DA cap CB = S, AC cap BD = O:
    # D=(0.8, 0.8), C=(5.2, 0.8), S=(3.0, 3.8)
    # A=(1.9, 2.3) on SD; B=(4.32, 2.0) on SC (t=0.4 from C to S)
    # AC: (1.9,2.3)-(5.2,0.8) => y - 0.8 = -1.5/3.3 (x - 5.2)
    # BD: (0.8,0.8)-(4.32,2.0) => y - 0.8 = 1.2/3.52 (x - 0.8)
    # Solve in exact floats: -15/33*(x - 5.2) = 12/35.2*(x - 0.8) => x = 3.04, y = 1.78 (computed cleanly in Python)
    # Even simpler exact intersection: use O=(3.0, 1.8) as center, pick D=(0.8, 0.8), C=(5.2, 0.8), S=(3.0, 3.8), A=(1.9, 2.3) -> already verified! Just make B NOT symmetric so quad isn't necessarily trapezoid, or keep clean trapezoid-like quad! Actually in Lesson 33 (Points & Rays), general quad or trapezoid both work cleanly; let's check B=(4.1, 2.3) vs skew B=(4.32, 2.0):
    # Let's compute exact intersection in Python:
    # Or pick O=(2.8, 1.8), A=(1.8, 2.4), C=(4.8, 0.6) [slope (0.6-1.8)/(4.8-2.8) = -0.6; (1.8-2.8)*(-0.6)+1.8 = 2.4 EXACT!]
    # Pick B=(4.0, 2.2), D=(0.8, 1.133)? Use slope 0.5: O=(2.8, 1.8), D=(0.8, 0.8), B=(4.4, 2.6)! Wait check S = DA cap CB!
    # Put S=(2.5, 4.0) first, D=(0.7, 0.8), C=(5.3, 0.6) -> no, let's compute exact lines from A, B, C, D or O!
    # Start with D=(0.8, 0.8), C=(5.2, 0.8), S=(3.0, 3.8), A=(1.9, 2.3), B=(4.1, 2.3) -> wait check AC cap BD = (3.0, 1.8), SD cap SC = S, and let's just draw dashed diagonal extensions clearly! Wait: in p4 dang20 we use the trapezoid; here in p2 dang8 let's use O=(3.0, 1.8), A=(1.9, 2.3), C=(5.2, 0.8) [slope (1.8-2.3)/(3.0-1.9)=-5/11? Check (5.2-3.0)*(-5/11)+1.8 = 0.8 EXACT!], B=(4.32, 2.0)? Check D on OB: (3.0, 1.8) + 2*(3.0 - 4.32, 1.8 - 2.0)? No, let O=(3.0, 1.8), B=(4.2, 2.2) [delta=(1.2, 0.4)], so D=(0.6, 1.0) [delta=(-2.4, -0.8)]!
    # Now check S = DA cap CB: DA from (0.6, 1.0) to (1.9, 2.3) [slope 1 -> y = x + 0.4]; CB from (5.2, 0.8) to (4.2, 2.2) [slope -1.4 -> y = 0.8 - 1.4(x - 5.2) = -1.4x + 8.08].
    # Meet: x + 0.4 = -1.4x + 8.08 => 2.4x = 7.68 => x = 3.2, y = 3.6!! EXACT TWO-DECIMAL COORDS!!
    # Verify:
    # S(3.2, 3.6): on DA (y = x + 0.4 -> 3.2 + 0.4 = 3.6) YES!
    # S(3.2, 3.6): on CB (y = -1.4(3.2) + 8.08 = -4.48 + 8.08 = 3.6) YES!
    # O(3.0, 1.8): on AC ((1.9, 2.3) to (5.2, 0.8)) -> (3.0-1.9)/(5.2-1.9) = 1.1/3.3 = 1/3; y = 2.3 - 1.5/3 = 1.8 YES!
    # O(3.0, 1.8): on BD ((4.2, 2.2) to (0.6, 1.0)) -> (3.0-4.2)/(0.6-4.2) = -1.2/-3.6 = 1/3; y = 2.2 - 1.2/3 = 1.8 YES!
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0.6,1.0);\n'
        '\\coordinate (C) at (5.2,0.8);\n'
        '\\coordinate (A) at (1.9,2.3);\n'
        '\\coordinate (B) at (4.2,2.2);\n'
        '\\coordinate (S) at (3.2,3.6);\n'
        '\\coordinate (O) at (3.0,1.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(S)--(B) (A)--(C) (B)--(D);\n'
        '\\fill (S) circle (1pt) node[above] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (O) circle (1pt) node[above=3pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pS, pA, pB, pC, pD, pO)
    noidungcauhoi = ('Cho tứ giác $%s%s%s%s$ có hai cạnh bên kéo dài cắt nhau tại $%s$ và hai đường chéo cắt nhau tại $%s$ (như hình vẽ).\\\\\n%s' % (pA, pB, pC, pD, pS, pO, tikz))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$; điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pA, pS, pD, pB, pS, pC),
         'Đúng. Trên đường thẳng $%s%s$ điểm $%s$ nằm giữa $%s$ và $%s$; trên đường thẳng $%s%s$ điểm $%s$ nằm giữa $%s$ và $%s$.' % (pS, pD, pA, pS, pD, pS, pC, pB, pS, pC)),
        ('Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pS, pD, pA),
         'Sai. Vì điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ và $%s$ nằm khác phía đối với $%s$.' % (pA, pS, pD, pS, pD, pA)),
    )
    pair2 = (
        ('\\True Điểm $%s$ vừa nằm giữa $%s$ và $%s$, vừa nằm giữa $%s$ và $%s$' % (pO, pA, pC, pB, pD),
         'Đúng. Giao điểm $%s$ của hai đường chéo nằm bên trong tứ giác nên $%s$ nằm giữa $%s, %s$ và giữa $%s, %s$.' % (pO, pO, pA, pC, pB, pD)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pO, pA, pB),
         'Sai. Ba điểm $%s, %s, %s$ không thẳng hàng nên $%s$ không thể nằm giữa $%s$ và $%s$.' % (pA, pO, pB, pO, pA, pB)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau; hai tia $%s%s$ và $%s%s$ trùng nhau' % (pS, pA, pS, pD, pS, pB, pS, pC),
         'Đúng. Trên đường thẳng $%s%s$, hai điểm $%s, %s$ nằm cùng phía đối với $%s$ nên hai tia $%s%s, %s%s$ trùng nhau; tương tự $%s%s$ và $%s%s$ trùng nhau.' % (pS, pD, pA, pD, pS, pS, pA, pS, pD, pS, pB, pS, pC)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pB, pB, pA),
         'Sai. Hai tia $%s%s$ và $%s%s$ có gốc khác nhau ($%s \\ne %s$) nên không phải hai tia đối nhau.' % (pA, pB, pB, pA, pA, pB)),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau; hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pO, pA, pO, pC, pO, pB, pO, pD),
         'Đúng. Vì $%s$ nằm giữa $%s, %s$ và giữa $%s, %s$ nên $(%s%s, %s%s)$ và $(%s%s, %s%s)$ đều là các cặp tia đối nhau.' % (pO, pA, pC, pB, pD, pO, pA, pO, pC, pO, pB, pO, pD)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pO, pA, pO, pB),
         'Sai. Ba điểm $%s, %s, %s$ không thẳng hàng nên hai tia $%s%s$ và $%s%s$ không tạo thành đường thẳng, do đó không đối nhau.' % (pA, pO, pB, pO, pA, pO, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

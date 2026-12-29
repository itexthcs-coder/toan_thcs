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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang11_p3_b1_c8_hh6(self):
    cfg = random.choice([1, 2, 3])
    if cfg == 1:
        pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'M', 'N', 'P', 'Q'], 6)
        p1, p2, p3, p4, p5, p6 = pts
        # Complete quadrilateral: 4 lines intersecting at 6 points
        # L1: y=0.8 (x=1,3,5.5 -> wait: exact coordinates of 4 intersecting lines!)
        # L1: y=0.8; L2: y=2.2 - 0.5x? Let's define 4 lines in integer/clean coords and compute intersections!
        # L1: (0.4, 0.8)-(5.6, 0.8) [y=0.8]
        # L2: (1.0, 0.3)-(3.4, 3.5) [y = 0.8 + 4/3*(x - 1.375)? Use clean points!]
        # Better: P1=(1.2,0.8), P2=(3.2,0.8), P3=(4.8,0.8), P4=(2.2,2.3), P5=(3.4,2.3) -> wait check P1-P4-P5?
        # Use 4 explicit intersecting lines:
        # L1: y = 0.8  (passing through P1=(1.2,0.8), P2=(2.8,0.8), P3=(4.8,0.8))
        # L2: line through P1=(1.2,0.8) and P4=(2.4,2.0) -> slope 1: y = x - 0.4. Passes through P6=(3.2, 2.8)
        # L3: line through P3=(4.8,0.8) and P4=(2.4,2.0) -> slope -0.5: y = -0.5x + 3.2.
        # L4: line through P2=(2.8,0.8) and P6=(3.2,2.8) -> slope 5? Too steep!
        # Let P5 be on L3 and L4! Find L3 cap L4:
        # Make L3 pass through P3=(5.0,0.8), P4=(2.6,2.0) [y = -0.5x + 3.3], and P5=(3.8, 1.4).
        # Then L4 passes through P2=(2.9,0.8) and P5=(3.8,1.4) [slope 0.6/0.9 = 2/3]!
        # Where does L4 meet L2 (P1=(1.1,0.8), P4=(2.6,2.0) -> slope 1.2/1.5 = 0.8: y = 0.8 + 0.8(x-1.1))?
        # 0.8 + 2/3(x - 2.9) = 0.8 + 0.8(x - 1.1) -> 2/3 x - 5.8/3 = 4/5 x - 4.4/5 -> solve cleanly using Fractions!
        # Actually use exact integer grid scaled by 0.6:
        # A=(2,0), B=(5,0), C=(8,0); D=(4,2), E=(6,1); line B-E is from (5,0) to (6,1) [y=x-5];
        # line A-D is from (2,0) to (4,2) [y=x-2]; wait same slope 1 -> parallel! Change A=(1,0), B=(4,0), C=(8,0); D=(3,2), E=(6,1):
        # line A-D: (1,0)->(3,2) slope 1: y = x - 1.
        # line C-D: (8,0)->(3,2) slope -2/5: passes through E=(5.5, 1)!
        # line B-E: (4,0)->(5.5,1) slope 2/3: y = 2/3(x - 4).
        # Intersect A-D (y=x-1) and B-E (y=2/3(x-4)): x - 1 = 2/3 x - 8/3 -> x/3 = -5/3 -> x=-5! Too far left!
        # Want F=(A-D) cap (B-E) on top! So slope(B-E) > slope(A-D) > 0:
        # A=(1,0), B=(3,0), C=(8,0); D=(4,2) -> slope(AD)=2/3; C=(8,0) to D=(4,2) passes through E=(6,1)!
        # Check B=(3,0) to E=(6,1): slope = 1/3 < 2/3 -> intersects on right? No, B-E is lower, goes right. Wait: to intersect on TOP, B must be RIGHT of A, or D lower than E!
        # Yes! Take A=(1,0), B=(4,0), C=(8,0); F=(5,4), on line A-F (y=x-1): D=(3,2); on line B-F (y=4(x-4)): E=(4.5, 2)?? Wait check collinearity of C, D, E:
        # C=(8,0), D=(3,2) -> y = -2/5(x-8). Meet B-F (y = 4x - 16): -0.4x + 3.2 = 4x - 16 -> 4.4x = 19.2 -> x = 48/11 (messy).
        # Want ALL 6 points integer or .5!
        # Take F=(4,3), A=(1,0) [y=x-1], B=(3,0) [y=3x-9].
        # Put D=(3,2) on A-F. Line C-D through C=(7,0) and D=(3,2): y = -0.5(x-7).
        # Intersect with B-F (y=3x-9): -0.5x + 3.5 = 3x - 9 -> 3.5x = 12.5 -> x=25/7.
        # Put F=(5,4), A=(1,0) [y=x-1], B=(2,0) [y=4/3(x-2)]. Still fraction.
        # Trick: start with F=(3,4), D=(2,2) on A-F [A=(1,0), slope 2], E=(4,2) on B-F [B=(5,0)? No, F=(3,4), E=(4,2) -> B=(5,0)! Wait D=(2,2), E=(4,2) are horizontal y=2 parallel to ABC!].
        # Skew D and E: F=(4,5), A=(1,0) [slope 5/3: D=(2.5,2.5)], wait F=(3,6), D=(2,4), A=(1,2)?
        # In integers: let L1: y=0, A=(0,0), B=(3,0), C=(9,0).
        # Let F=(3,6) -> B-F is vertical x=3!
        # Then A-F is y=2x. Take D=(1,2) on A-F.
        # Line C-D from (9,0) to (1,2): slope -1/4 -> y = -1/4(x-9).
        # Meet vertical B-F (x=3): y = -1/4(3-9) = 1.5! So E=(3, 1.5)!
        # ALL coordinates clean decimals, NO parallel except none! Scale by 0.5 and shift (+0.5, +0.6):
        # A=(0.5,0.6), B=(2.0,0.6), C=(5.0,0.6), D=(1.0,1.6), E=(2.0,1.35), F=(2.0,3.6).
        coords = [(0.5, 0.6), (2.0, 0.6), (5.0, 0.6), (1.0, 1.6), (2.0, 1.35), (2.0, 3.6)]
        # Extend lines:
        # L1 (ABC): (0.0,0.6)--(5.6,0.6)
        # L2 (ADF): (0.2,0.0)--(2.3,4.2)  [y = 0.6 + 2(x-0.5) = 2x - 0.4]
        # L3 (BEF): (2.0,0.1)--(2.0,4.1)  [x = 2.0]
        # L4 (DEC): (0.2,1.8)--(5.6,0.45) [y = 1.6 - 0.25(x-1.0) = 1.85 - 0.25x]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0.5,0.6);\n'
            '\\coordinate (B) at (2.0,0.6);\n'
            '\\coordinate (C) at (5.0,0.6);\n'
            '\\coordinate (D) at (1.0,1.6);\n'
            '\\coordinate (E) at (2.0,1.35);\n'
            '\\coordinate (F) at (2.0,3.6);\n'
            '\\draw[line width=1pt] (0.0,0.6)--(5.6,0.6);\n'
            '\\draw[line width=1pt] (0.2,0.0)--(2.3,4.2);\n'
            '\\draw[line width=1pt] (2.0,0.1)--(2.0,4.1);\n'
            '\\draw[line width=1pt] (0.2,1.8)--(5.6,0.45);\n'
            '\\fill (A) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (B) circle (1.2pt) node[below right] {$%s$};\n'
            '\\fill (C) circle (1.2pt) node[above right] {$%s$};\n'
            '\\fill (D) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (E) circle (1.2pt) node[above right] {$%s$};\n'
            '\\fill (F) circle (1.2pt) node[left=2pt] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (p1, p2, p3, p4, p5, p6)
        ans = 7
        kq_str = str(ans)
        noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm $4$ đường thẳng đôi một cắt nhau tại $6$ điểm $%s, %s, %s, %s, %s, %s$. Nếu vẽ tất cả các đường thẳng đi qua từng cặp điểm trong $6$ điểm đó (kể cả $4$ đường thẳng có sẵn), ta thu được tất cả bao nhiêu đường thẳng phân biệt?\\\\\n%s' % (p1, p2, p3, p4, p5, p6, tikz))
        loigiai = (
            'Từ $6$ điểm trên, nếu không có ba điểm nào thẳng hàng ta vẽ được: $\\dfrac{6 \\cdot 5}{2} = 15$ (đường thẳng).\\\\\n'
            'Trên hình có $4$ đường thẳng mà mỗi đường đi qua đúng $3$ điểm là $(%s, %s, %s)$, $(%s, %s, %s)$, $(%s, %s, %s)$ và $(%s, %s, %s)$.\\\\\n'
            'Mỗi bộ ba điểm thẳng hàng làm giảm đi $3 - 1 = 2$ đường thẳng.\\\\\n'
            'Vậy số đường thẳng phân biệt vẽ được là: $15 - 4 \\cdot 2 = 7$ (đường thẳng).'
        ) % (p1, p2, p3, p1, p4, p6, p2, p5, p6, p4, p5, p3)
    elif cfg == 2:
        pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 7)
        pA, pB1, pB2, pB3, pC1, pC2, pC3 = pts
        # 3 rays from A=(0.6, 1.8) cutting 2 lines:
        # Ray 1 (horizontal): A=(0.6,1.8), B1=(2.4,1.8), C1=(4.6,1.8) -> y=1.8
        # Ray 2 (up-right, slope 0.5): y = 1.8 + 0.5(x - 0.6) -> at x=2.6: y=2.8; at x=5.0: y=4.0 -> make slope 0.4: B2=(2.6, 2.6), C2=(5.1, 3.6) -> wait keep line B1-B2-B3 and C1-C2-C3 straight!
        # Let d1 be vertical x=2.6: B1=(2.6, 1.8), B2=(2.6, 2.6), B3=(2.6, 0.8) [Ray2 slope 0.4, Ray3 slope -0.5]
        # Let d2 be slanted: C1=(4.6, 1.8) on Ray1; Ray2 at x=4.8 -> y=1.8 + 0.4(4.2)=3.48; even simpler, keep C1=(4.6, 1.8), C2=(5.2, 3.64)? No!
        # Pick d2 with clean integer coords: line from (4.2, 3.6) through (4.6, 1.8) to (5.0, 0.0)?
        # Intersect Ray1(y=1.8), Ray2(y = 1.8 + 0.4(x-0.6)), Ray3(y = 1.8 - 0.5(x-0.6)) with d2: x = 4.6! (d1 // d2)
        # Shift A to (0.6, 2.0):
        # Ray1: y = 2.0 -> B1=(2.6, 2.0), C1=(4.6, 2.0)
        # Ray2: y = 2.0 + 0.4(x-0.6) -> B2=(2.6, 2.8), C2=(4.6, 3.6)
        # Ray3: y = 2.0 - 0.5(x-0.6) -> B3=(2.6, 1.0), C3=(4.6, 0.0)
        # Only the 3 rays + d1 + d2 = 5 collinear triples!
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0.6,2.0);\n'
            '\\coordinate (B1) at (2.6,2.0);\n'
            '\\coordinate (B2) at (2.6,2.8);\n'
            '\\coordinate (B3) at (2.6,1.0);\n'
            '\\coordinate (C1) at (4.6,2.0);\n'
            '\\coordinate (C2) at (4.6,3.6);\n'
            '\\coordinate (C3) at (4.6,0.0);\n'
            '\\draw[line width=1pt] (0.1,2.0)--(5.2,2.0);\n'
            '\\draw[line width=1pt] (0.1,1.8)--(5.2,3.84);\n'
            '\\draw[line width=1pt] (0.1,2.25)--(5.0,-0.2);\n'
            '\\draw[line width=1pt] (2.6,0.4)--(2.6,3.4);\n'
            '\\draw[line width=1pt] (4.6,-0.4)--(4.6,4.0);\n'
            '\\fill (A) circle (1.2pt) node[above=2pt] {$%s$};\n'
            '\\fill (B1) circle (1.2pt) node[below left] {$%s$};\n'
            '\\fill (B2) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (B3) circle (1.2pt) node[below left] {$%s$};\n'
            '\\fill (C1) circle (1.2pt) node[below right] {$%s$};\n'
            '\\fill (C2) circle (1.2pt) node[above right] {$%s$};\n'
            '\\fill (C3) circle (1.2pt) node[below right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB1, pB2, pB3, pC1, pC2, pC3)
        ans = 11
        kq_str = str(ans)
        noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm $5$ đường thẳng cắt nhau tại $7$ điểm $%s, %s, %s, %s, %s, %s, %s$. Nếu vẽ tất cả các đường thẳng đi qua từng cặp điểm trong $7$ điểm đó (kể cả $5$ đường thẳng có sẵn), ta thu được tất cả bao nhiêu đường thẳng phân biệt?\\\\\n%s' % (pA, pB1, pB2, pB3, pC1, pC2, pC3, tikz))
        loigiai = (
            'Nếu trong $7$ điểm không có ba điểm nào thẳng hàng thì vẽ được: $\\dfrac{7 \\cdot 6}{2} = 21$ (đường thẳng).\\\\\n'
            'Quan sát hình vẽ, có đúng $5$ bộ ba điểm thẳng hàng nằm trên $5$ đường thẳng đã vẽ là: $(%s, %s, %s)$, $(%s, %s, %s)$, $(%s, %s, %s)$, $(%s, %s, %s)$ và $(%s, %s, %s)$.\\\\\n'
            'Mỗi bộ ba điểm thẳng hàng làm giảm đi $3 - 1 = 2$ đường thẳng, nên số đường thẳng giảm đi là $5 \\cdot 2 = 10$.\\\\\n'
            'Vậy số đường thẳng phân biệt vẽ được là: $21 - 10 = 11$ (đường thẳng).'
        ) % (pA, pB1, pC1, pA, pB2, pC2, pA, pB3, pC3, pB2, pB1, pB3, pC2, pC1, pC3)
    else:
        pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M'], 7)
        pA, pB, pC, pD, pE, pH, pK = pts
        # Triangle ABC with 2 points D, E on AB; 1 point H on AC; 1 point K on BC -> 7 pts
        # Coordinates: B=(0.8, 0.8), C=(5.2, 0.8), A=(3.0, 3.2)
        # AB midpoint/trisection: D=(1.533,1.6), E=(2.267,2.4)? Use A=(3.0, 3.5), B=(0.6, 0.8), C=(5.4, 0.8):
        # AB = (2.4, 2.7) -> trisection: D=(1.4, 1.7), E=(2.2, 2.6)! Exact!
        # AC midpoint: H=(4.2, 2.15)! Exact!
        # BC midpoint: K=(3.0, 0.8)! Exact!
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0.6,0.8);\n'
            '\\coordinate (C) at (5.4,0.8);\n'
            '\\coordinate (A) at (3.0,3.5);\n'
            '\\coordinate (D) at (1.4,1.7);\n'
            '\\coordinate (E) at (2.2,2.6);\n'
            '\\coordinate (H) at (4.2,2.15);\n'
            '\\coordinate (K) at (3.0,0.8);\n'
            '\\draw[line width=1pt] (0.0,0.8)--(6.0,0.8);\n'
            '\\draw[line width=1pt] (0.15,0.29)--(3.4,3.95);\n'
            '\\draw[line width=1pt] (2.6,3.95)--(5.85,0.29);\n'
            '\\fill (A) circle (1.2pt) node[right=3pt] {$%s$};\n'
            '\\fill (B) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (C) circle (1.2pt) node[above right] {$%s$};\n'
            '\\fill (D) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (E) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (H) circle (1.2pt) node[above right] {$%s$};\n'
            '\\fill (K) circle (1.2pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB, pC, pD, pE, pH, pK)
        ans = 12
        kq_str = str(ans)
        noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm $3$ đường thẳng cắt nhau và $7$ điểm $%s, %s, %s, %s, %s, %s, %s$. Nếu vẽ tất cả các đường thẳng đi qua từng cặp điểm trong $7$ điểm đó (kể cả $3$ đường thẳng có sẵn), ta thu được tất cả bao nhiêu đường thẳng phân biệt?\\\\\n%s' % (pA, pB, pC, pD, pE, pH, pK, tikz))
        loigiai = (
            'Nếu trong $7$ điểm không có ba điểm nào thẳng hàng thì vẽ được: $\\dfrac{7 \\cdot 6}{2} = 21$ (đường thẳng).\\\\\n'
            'Trên hình vẽ có $3$ đường thẳng chứa nhiều điểm thẳng hàng là:\\\\\n'
            '- Đường thẳng $%s%s$ đi qua $4$ điểm $%s, %s, %s, %s$ nên làm giảm $\\dfrac{4 \\cdot 3}{2} - 1 = 5$ (đường thẳng).\\\\\n'
            '- Đường thẳng $%s%s$ đi qua $3$ điểm $%s, %s, %s$ nên làm giảm $3 - 1 = 2$ (đường thẳng).\\\\\n'
            '- Đường thẳng $%s%s$ đi qua $3$ điểm $%s, %s, %s$ nên làm giảm $3 - 1 = 2$ (đường thẳng).\\\\\n'
            'Vậy tổng số đường thẳng phân biệt vẽ được là: $21 - (5 + 2 + 2) = 12$ (đường thẳng).'
        ) % (pA, pB, pA, pE, pD, pB, pA, pC, pA, pH, pC, pB, pC, pB, pK, pC)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

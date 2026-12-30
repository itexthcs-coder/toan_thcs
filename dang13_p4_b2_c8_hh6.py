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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang13_p4_b2_c8_hh6(self):
    cfg = random.choice([1, 2])
    pts1 = random.sample(['A', 'B', 'C'], 3)
    pts2 = random.sample(['M', 'N', 'P'], 3)
    pA, pB, pC = pts1
    pM, pN, pP = pts2
    pO = random.choice(['O', 'I'])
    if cfg == 1:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (2.8,2.8);\n'
            '\\coordinate (A) at (1.9,1.4);\n'
            '\\coordinate (B) at (2.8,1.4);\n'
            '\\coordinate (C) at (3.7,1.4);\n'
            '\\coordinate (M) at (1.0,0);\n'
            '\\coordinate (N) at (2.8,0);\n'
            '\\coordinate (P) at (4.6,0);\n'
            '\\draw[line width=1pt] (0,1.4)--(5.6,1.4) node[right] {$a$};\n'
            '\\draw[line width=1pt] (0,0)--(5.6,0) node[right] {$b$};\n'
            '\\draw[line width=1pt] (O)--(0.68,-0.5);\n'
            '\\draw[line width=1pt] (O)--(2.8,-0.5);\n'
            '\\draw[line width=1pt] (O)--(4.92,-0.5);\n'
            '\\fill (O) circle (1pt) node[above] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above left=1pt] {$%s$};\n'
            '\\fill (B) circle (1pt) node[above left=1pt] {$%s$};\n'
            '\\fill (C) circle (1pt) node[above right=1pt] {$%s$};\n'
            '\\fill (M) circle (1pt) node[below left=1pt] {$%s$};\n'
            '\\fill (N) circle (1pt) node[below left=1pt] {$%s$};\n'
            '\\fill (P) circle (1pt) node[below right=1pt] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pO, pA, pB, pC, pM, pN, pP)
        q_part_a = 'Trên mỗi tia xuất phát từ $%s$, các cặp điểm $(%s, %s)$, $(%s, %s)$, $(%s, %s)$ nằm cùng phía hay khác phía đối với điểm $%s$? Hai tia $%s%s$ và $%s%s$ trùng nhau hay đối nhau?' % (pO, pA, pM, pB, pN, pC, pP, pO, pO, pA, pO, pM)
        a_part_a = (
            'Trên mỗi tia xuất phát từ $%s$, điểm thuộc đường thẳng $a$ nằm giữa điểm $%s$ và điểm tương ứng thuộc đường thẳng $b$ (cụ thể: $%s$ nằm giữa $%s$ và $%s$; $%s$ nằm giữa $%s$ và $%s$; $%s$ nằm giữa $%s$ và $%s$).\\\\\n'
            'Do đó các cặp điểm $(%s, %s)$, $(%s, %s)$, $(%s, %s)$ đều nằm cùng phía đối với điểm $%s$, và hai tia $%s%s$, $%s%s$ trùng nhau.'
        ) % (pO, pO, pA, pO, pM, pB, pO, pN, pC, pO, pP, pA, pM, pB, pN, pC, pP, pO, pO, pA, pO, pM)
        mid_rays = '($%s%s$ và $%s%s$ là hai tia đối nhau trên đường thẳng $%s%s$; còn các tia trên $a$ là $%s%s$ và $%s%s$ đối nhau tại $%s$, trên $b$ là $%s%s$ và $%s%s$ đối nhau tại $%s$)' % (pB, pO, pB, pN, pO, pN, pB, pA, pB, pC, pB, pN, pM, pN, pP, pN)
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (2.8,1.2);\n'
            '\\coordinate (A) at (1.5,2.4);\n'
            '\\coordinate (B) at (2.8,2.4);\n'
            '\\coordinate (C) at (4.1,2.4);\n'
            '\\coordinate (M) at (4.1,0);\n'
            '\\coordinate (N) at (2.8,0);\n'
            '\\coordinate (P) at (1.5,0);\n'
            '\\draw[line width=1pt] (0,2.4)--(5.6,2.4) node[right] {$a$};\n'
            '\\draw[line width=1pt] (0,0)--(5.6,0) node[right] {$b$};\n'
            '\\draw[line width=1pt] (0.96,2.9)--(4.64,-0.5);\n'
            '\\draw[line width=1pt] (2.8,2.9)--(2.8,-0.5);\n'
            '\\draw[line width=1pt] (4.64,2.9)--(0.96,-0.5);\n'
            '\\fill (O) circle (1pt) node[right=3pt] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above right=1pt] {$%s$};\n'
            '\\fill (B) circle (1pt) node[above left=1pt] {$%s$};\n'
            '\\fill (C) circle (1pt) node[above left=1pt] {$%s$};\n'
            '\\fill (M) circle (1pt) node[below left=1pt] {$%s$};\n'
            '\\fill (N) circle (1pt) node[below left=1pt] {$%s$};\n'
            '\\fill (P) circle (1pt) node[below right=1pt] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pO, pA, pB, pC, pM, pN, pP)
        q_part_a = 'Trên ba đường thẳng đi qua $%s$, các cặp điểm $(%s, %s)$, $(%s, %s)$, $(%s, %s)$ nằm cùng phía hay khác phía đối với điểm $%s$? Hai tia $%s%s$ và $%s%s$ trùng nhau hay đối nhau?' % (pO, pA, pM, pB, pN, pC, pP, pO, pO, pA, pO, pM)
        a_part_a = (
            'Điểm $%s$ nằm giữa ba cặp điểm $(%s, %s)$, $(%s, %s)$, $(%s, %s)$ trên ba đường thẳng cắt nhau tại $%s$.\\\\\n'
            'Do đó các cặp điểm $(%s, %s)$, $(%s, %s)$, $(%s, %s)$ đều nằm khác phía đối với điểm $%s$, và hai tia $%s%s$, $%s%s$ là hai tia đối nhau.'
        ) % (pO, pA, pM, pB, pN, pC, pP, pO, pA, pM, pB, pN, pC, pP, pO, pO, pA, pO, pM)
        mid_rays = '(trên $a$ có $%s%s$ và $%s%s$ đối nhau tại $%s$; trên $b$ có $%s%s$ và $%s%s$ đối nhau tại $%s$)' % (pB, pA, pB, pC, pB, pN, pM, pN, pP, pN)
    noidungcauhoi = (
        'Quan sát hình vẽ dưới đây gồm hai đường thẳng song song $a // b$ và ba đường thẳng (hoặc tia) đồng quy tại $%s$ cắt $a$ lần lượt tại $%s, %s, %s$ và cắt $b$ lần lượt tại $%s, %s, %s$:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item %s\n'
        '\\item Liệt kê toàn bộ $5$ bộ ba điểm thẳng hàng trên hình vẽ (không phân biệt thứ tự) và chỉ ra một cặp tia đối nhau có gốc tại $%s$ và một cặp tia đối nhau có gốc tại $%s$.\n'
        '\\end{enumEX}'
    ) % (pO, pA, pB, pC, pM, pN, pP, tikz, q_part_a, pB, pN)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item %s\n'
        '\\item Năm bộ ba điểm thẳng hàng trên hình là: $(%s, %s, %s)$ trên $a$; $(%s, %s, %s)$ trên $b$; cùng với ba bộ ba trên ba đường đi qua $%s$ là $(%s, %s, %s)$, $(%s, %s, %s)$ và $(%s, %s, %s)$.\\\\\n'
        'Các cặp tia đối nhau %s.\n'
        '\\end{enumEX}'
    ) % (a_part_a, pA, pB, pC, pM, pN, pP, pO, pO, pA, pM, pO, pB, pN, pO, pC, pP, mid_rays)
    return _p4_wrap(noidungcauhoi, loigiai)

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
def bt_dang6_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.8,2.6);\n'
        '\\coordinate (B) at (1.3,0.7);\n'
        '\\coordinate (C) at (4.3,0.7);\n'
        '\\coordinate (D) at (2.8,0.7);\n'
        '\\draw[line width=1pt] (0.4,0.7)--(5.2,0.7);\n'
        '\\draw[line width=1pt] (B)--(3.3,3.23) node[above right] {$m$};\n'
        '\\draw[line width=1pt] (C)--(2.3,3.23) node[above left] {$n$};\n'
        '\\fill (A) circle (1pt) node[left=4pt] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0.4,0.7) {$x$};\n'
        '\\node[right] at (5.2,0.7) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = (
        'Quan sát hình vẽ dưới đây, trong đó điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ trên đường thẳng $xy$, hai tia $%sm$ và $%sn$ lần lượt đi qua $%s$:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên tất cả các tia phân biệt được vẽ sẵn trên hình (chỉ nêu một tên đại diện cho mỗi tia và ghi rõ các tên gọi khác của nó nếu có).\n'
        '\\item Chỉ ra tất cả các cặp tia đối nhau xuất hiện trên hình vẽ. Giải thích vì sao hai tia $%s%s$ và $%s%s$ không phải là hai tia đối nhau.\n'
        '\\end{enumEX}'
    ) % (pD, pB, pC, pB, pC, pA, tikz, pB, pC, pC, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên hình vẽ có tất cả $10$ tia phân biệt được vẽ sẵn:\n'
        '\\begin{itemize}\n'
        '\\item Gốc $%s$: tia $%sm$ và tia $%sn$ ($2$ tia).\n'
        '\\item Gốc $%s$: tia $%sm$ (còn gọi là tia $%s%s$), tia $%sx$ và tia $%sy$ (còn gọi là tia $%s%s$, $%s%s$) ($3$ tia).\n'
        '\\item Gốc $%s$: tia $%sn$ (còn gọi là tia $%s%s$), tia $%sx$ (còn gọi là tia $%s%s$, $%s%s$) và tia $%sy$ ($3$ tia).\n'
        '\\item Gốc $%s$: tia $%sx$ (còn gọi là tia $%s%s$) và tia $%sy$ (còn gọi là tia $%s%s$) ($2$ tia).\n'
        '\\end{itemize}\n'
        '\\item Trên đường thẳng $xy$, mỗi điểm $%s, %s, %s$ tạo thành một cặp tia đối nhau. Vậy có $3$ cặp tia đối nhau trên hình là: $(%sx, %sy)$, $(%sx, %sy)$ và $(%sx, %sy)$.\\\\\n'
        'Hai tia $%s%s$ và $%s%s$ có gốc khác nhau ($%s \\ne %s$) nên không thể là hai tia đối nhau (hai tia đối nhau phải chung gốc).\n'
        '\\end{enumEX}'
    ) % (pA, pA, pA, pB, pB, pB, pA, pB, pB, pB, pD, pB, pC, pC, pC, pC, pA, pC, pC, pD, pC, pB, pC, pD, pD, pD, pB, pD, pD, pC, pB, pD, pC, pB, pB, pD, pD, pC, pC, pB, pC, pC, pB, pB, pC)
    return _p4_wrap(noidungcauhoi, loigiai)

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

def bt_dang13_p3_b1_c8_hh6(self):
    layout = random.choice([1, 2, 3])
    if layout == 1:
        labels = random.sample(['a', 'b', 'c', 'd', 'e', 'm', 'n'], 5)
        la, lb, lc, ld, le = labels
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
            '\\draw[line width=1pt] (0.8,0)--(0.8,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (2.4,0)--(2.4,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (4.0,0)--(4.0,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (0,1.6)--(4.8,1.6) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0,0.8)--(4.8,3.2) node[right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (la, lb, lc, ld, le)
        ans = 7
        kq_str = str(ans)
        noidungcauhoi = ('Quan sát $5$ đường thẳng $%s, %s, %s, %s, %s$ được vẽ trên lưới ô vuông dưới đây. Tổng số giao điểm của $5$ đường thẳng đó (tính cả các giao điểm nằm trong và trên viền lưới ô vuông) là bao nhiêu?\\\\\n%s' % (la, lb, lc, ld, le, tikz))
        loigiai = (
            'Ba đường thẳng $%s, %s, %s$ cùng đi theo đường kẻ dọc nên song song với nhau ($0$ giao điểm).\\\\\n'
            'Đường thẳng $%s$ cắt cả $%s, %s, %s$ tại $3$ giao điểm.\\\\\n'
            'Đường thẳng $%s$ cắt cả $%s, %s, %s$ tại $3$ giao điểm khác và cắt đường thẳng $%s$ tại $1$ giao điểm (nằm trên đường lưới dọc giữa $%s$ và $%s$).\\\\\n'
            'Vậy tổng số giao điểm trên hình là: $3 + 3 + 1 = 7$ (giao điểm).'
        ) % (la, lb, lc, ld, la, lb, lc, le, la, lb, lc, ld, la, lb)
    elif layout == 2:
        labels = random.sample(['a', 'b', 'c', 'd', 'e', 'x', 'y'], 6)
        la, lb, lc, ld, le, lf = labels
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
            '\\draw[line width=1pt] (0.8,0)--(0.8,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (1.6,0)--(1.6,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (3.2,0)--(3.2,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (4.0,0)--(4.0,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (0,1.6)--(4.8,1.6) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0.8,3.2)--(4.0,0) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (la, lb, lc, ld, le, lf)
        ans = 9
        kq_str = str(ans)
        noidungcauhoi = ('Quan sát $6$ đường thẳng $%s, %s, %s, %s, %s, %s$ được vẽ trên lưới ô vuông dưới đây. Tổng số giao điểm của $6$ đường thẳng đó (tính cả trên viền lưới ô vuông) là bao nhiêu?\\\\\n%s' % (la, lb, lc, ld, le, lf, tikz))
        loigiai = (
            'Bốn đường thẳng $%s, %s, %s, %s$ song song với nhau ($0$ giao điểm).\\\\\n'
            'Đường thẳng $%s$ cắt cả $4$ đường thẳng trên tại $4$ giao điểm.\\\\\n'
            'Đường thẳng $%s$ cắt cả $4$ đường thẳng song song tại $4$ giao điểm và cắt $%s$ tại $1$ giao điểm mới (nằm giữa $%s$ và $%s$).\\\\\n'
            'Vậy tổng số giao điểm là: $4 + 4 + 1 = 9$ (giao điểm).'
        ) % (la, lb, lc, ld, le, lf, le, lb, lc)
    else:
        labels = random.sample(['a', 'b', 'c', 'd', 'e', 'm', 'n'], 6)
        la, lb, lc, ld, le, lf = labels
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
            '\\draw[line width=1pt] (0,0.8)--(4.8,0.8) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0,1.6)--(4.8,1.6) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0,2.4)--(4.8,2.4) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0.8,0)--(0.8,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (4.0,0)--(4.0,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (0,0)--(4.8,3.2) node[above right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (la, lb, lc, ld, le, lf)
        ans = 11
        kq_str = str(ans)
        noidungcauhoi = ('Quan sát $6$ đường thẳng $%s, %s, %s, %s, %s, %s$ được vẽ trên lưới ô vuông dưới đây. Tổng số giao điểm của $6$ đường thẳng đó (tính cả các giao điểm nằm trong và trên lưới) là bao nhiêu?\\\\\n%s' % (la, lb, lc, ld, le, lf, tikz))
        loigiai = (
            'Ba đường thẳng ngang $%s, %s, %s$ song song với nhau và hai đường thẳng dọc $%s, %s$ song song với nhau, tạo thành $3 \\cdot 2 = 6$ giao điểm.\\\\\n'
            'Đường thẳng chéo $%s$ cắt cả $5$ đường thẳng $%s, %s, %s, %s, %s$ và không đi qua bất kì giao điểm nào trong $6$ giao điểm trên, nên tạo thêm $5$ giao điểm hoàn toàn mới.\\\\\n'
            'Vậy tổng số giao điểm trên hình là: $6 + 5 = 11$ (giao điểm).'
        ) % (la, lb, lc, ld, le, lf, la, lb, lc, ld, le)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

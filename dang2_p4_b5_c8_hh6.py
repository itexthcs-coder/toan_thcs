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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang2_p4_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 3)
    pA, pB, pC = pts
    r1, r2 = random.choice([('x', 'y'), ('m', 'n')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.2,0);\n'
        '\\coordinate (B) at (3.6,2.1);\n'
        '\\coordinate (C) at (2.9,1.05);\n'
        '\\draw[line width=1pt] (0,0)--(5.2,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[right] {$%s$};\n'
        '\\node[left] at (0,0) {$%s$};\n'
        '\\node[right] at (5.2,0) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, r1, r2)
    noidungcauhoi = (
        'Thực hiện vẽ hình và trả lời các câu hỏi sau:\\\\\n'
        'Vẽ đường thẳng $%s%s$, lấy điểm $%s$ thuộc đường thẳng $%s%s$ và điểm $%s$ không thuộc đường thẳng $%s%s$, rồi nối $%s$ và $%s$. Trên đoạn thẳng $%s%s$ lấy điểm $%s$ nằm giữa $%s$ và $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình theo mô tả trên và đọc tên tất cả các góc có đỉnh $%s$ (kể cả góc bẹt), chỉ rõ góc nào là góc bẹt.\n'
        '\\item Giải thích vì sao điểm $%s$ không phải là điểm trong của góc $\\widehat{%s%s%s}$, và cho biết hai kí hiệu $\\widehat{%s%s%s}$ với $\\widehat{%s%s%s}$ có chỉ cùng một góc không.\n'
        '\\end{enumEX}'
    ) % (r1, r2, pA, r1, r2, pB, r1, r2, pA, pB, pA, pB, pC, pA, pB, pA, pC, r1, pA, pB, r1, pA, pC, r1, pA, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa:\n%s\n'
        'Từ đỉnh $%s$ có $3$ tia là $%s%s, %s%s, %s%s$, tạo thành $3$ góc có đỉnh $%s$ gồm: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và góc bẹt $\\widehat{%s%s%s}$.\\\\\n'
        'Trong đó góc $\\widehat{%s%s%s}$ là góc bẹt vì hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\n'
        '\\item Vì $%s$ nằm trên đoạn thẳng $%s%s$ nên $%s$ nằm trên cạnh $%s%s$ của góc $\\widehat{%s%s%s}$, do đó $%s$ không phải là điểm trong của góc $\\widehat{%s%s%s}$.\\\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên tia $%s%s$ trùng với tia $%s%s$, suy ra $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ chỉ cùng một góc.\n'
        '\\end{enumEX}'
    ) % (tikz, pA, pA, r1, pA, pB, pA, r2, pA, r1, pA, pB, pB, pA, r2, r1, pA, r2, r1, pA, r2, pA, r1, pA, r2, pC, pA, pB, pC, pA, pB, r1, pA, pB, pC, r1, pA, pB, pC, pA, pB, pA, pC, pA, pB, r1, pA, pC, r1, pA, pB)
    return _p4_wrap(noidungcauhoi, loigiai)

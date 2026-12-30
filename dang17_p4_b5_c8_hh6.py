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


def bt_dang17_p4_b5_c8_hh6(self):
    # Real-world 2: Goc sut bong da (H.8.42 SGK tr.58 + TikZ)
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'Q'], 7)
    pA, pB, pC, pM, pN, pP, pQ = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (1.5,2.6);\n'
        '\\coordinate (C) at (4.5,2.6);\n'
        '\\coordinate (A) at (2.2,0);\n'
        '\\draw[line width=1pt] (B)--(C);\n'
        '\\draw[line width=1pt] (0.5,2.6)--(5.5,2.6);\n'
        '\\draw[line width=1pt, dashed, ->] (A)--(1.24,3.64);\n'
        '\\draw[line width=1pt, dashed, ->] (A)--(5.36,3.56);\n'
        '\\fill (A) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1.3pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1.3pt) node[below right] {$%s$};\n'
        '\\fill (2.9,2.6) circle (1.3pt) node[above] {$%s$};\n'
        '\\fill (3.1,1.6) circle (1.3pt) node[right] {$%s$};\n'
        '\\fill (0.8,1.5) circle (1.3pt) node[left] {$%s$};\n'
        '\\fill (1.85,1.3) circle (1.3pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pM, pN, pP, pQ)
    noidungcauhoi = (
        'Trong một pha bóng đá, tiền đạo ở vị trí $%s$ chuẩn bị sút vào khung thành có hai cột dọc tại $%s, %s$. Thủ môn đứng tại $%s$ giữa $%s$ và $%s$; hậu vệ $%s$ đứng ở phía trước cầu môn; hai cầu thủ khác ở vị trí $%s$ và $%s$ (với $%s$ nằm giữa $%s$ và $%s$) như sơ đồ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu đỉnh, hai cạnh của góc sút $\\widehat{%s%s%s}$ và giải thích trong các cầu thủ tại $%s, %s, %s, %s$, những ai đang nằm trong góc sút đó.\n'
        '\\item Nếu cầu thủ $%s$ chạy đến đứng ngay trên vạch vôi cầu môn tại điểm $%s$ giữa hai cột dọc $%s, %s$ thì hai tia $%s%s, %s%s$ tạo thành góc gì? Khi đó có thể sút hướng thẳng từ ngoài vào cầu môn qua góc không bẹt được nữa không?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pM, pB, pC, pN, pP, pQ, pQ, pA, pB, tikz, pB, pA, pC, pM, pN, pP, pQ, pA, pM, pB, pC, pM, pB, pM, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Góc sút $\\widehat{%s%s%s}$ có đỉnh là $%s$ và hai cạnh là hai tia $%s%s, %s%s$.\\\\\n'
        '- Thủ môn $%s$ nằm giữa $%s, %s$ thuộc hai cạnh góc và hậu vệ $%s$ nằm trong phần giới hạn bởi hai tia $%s%s, %s%s$ nên cả $%s$ và $%s$ đều nằm trong góc sút.\\\\\n'
        '- Cầu thủ $%s$ đứng bên ngoài tia $%s%s$, còn cầu thủ $%s$ đứng trên cạnh $%s%s$ của góc nên $%s$ và $%s$ đều không nằm trong góc sút.\n'
        '\\item Khi cầu thủ đứng tại điểm $%s$ nằm giữa hai cột dọc $%s$ và $%s$, hai tia $%s%s$ và $%s%s$ là hai tia đối nhau nên tạo thành góc bẹt $\\widehat{%s%s%s}$.\\\\\n'
        'Do đó bóng đã nằm ngay trên đường biên khung thành, không còn góc sút (không bẹt) hướng từ ngoài sân vào cầu môn nữa.\n'
        '\\end{enumEX}'
    ) % (pB, pA, pC, pA, pA, pB, pA, pC, pM, pB, pC, pN, pA, pB, pA, pC, pM, pN, pP, pA, pB, pQ, pA, pB, pP, pQ, pM, pB, pC, pM, pB, pM, pC, pB, pM, pC)
    return _p4_wrap(noidungcauhoi, loigiai)

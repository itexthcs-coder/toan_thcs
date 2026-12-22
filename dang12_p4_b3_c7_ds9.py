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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang12_p4_b3_c7_ds9(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_tot = random.choice([200, 250])
        step = 2 if n_tot == 200 else 4
        while True:
            p1 = random.randrange(12, 21, step)
            p2 = random.randrange(32, 41, step)
            p3 = random.randrange(24, 37, step)
            p4 = 100 - (p1 + p2 + p3)
            if 8 <= p4 <= 20:
                break

        c1 = (n_tot * p1) // 100
        c2 = (n_tot * p2) // 100
        c3 = (n_tot * p3) // 100
        c4 = (n_tot * p4) // 100

        a1 = random.randint(max(5, c1 // 4), c1 - max(5, c1 // 4))
        a2 = random.randint(max(10, c2 // 4), c2 - max(10, c2 // 4))
        a3 = random.randint(max(10, c3 // 4), c3 - max(10, c3 // 4))
        a4 = random.randint(max(5, c4 // 4), c4 - max(5, c4 // 4))
        b1, b2, b3, b4 = c1 - a1, c2 - a2, c3 - a3, c4 - a4

        y1 = round(p1 * 0.07, 2)
        y2 = round(p2 * 0.07, 2)
        y3 = round(p3 * 0.07, 2)
        y4 = round(p4 * 0.07, 2)

        tikz_sol = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0) -- (5.5,0) node[below] {Thời gian (giờ)};
\\draw[->, line width=1pt] (0,0) -- (0,3.3) node[left] {Tần số tương đối (\\%%)};
\\foreach \\y/\\lbl in {0.7/10, 1.4/20, 2.1/30, 2.8/40} {
    \\draw[line width=1pt] (-0.08,\\y) -- (0.08,\\y) node[left=4pt] {$\\lbl$};
}
\\draw[line width=1pt] (1,%s) -- (2,%s) -- (3,%s) -- (4,%s);
\\fill (1,%s) circle (1pt) node[above] {$%s\\%%$};
\\fill (2,%s) circle (1pt) node[above] {$%s\\%%$};
\\fill (3,%s) circle (1pt) node[above] {$%s\\%%$};
\\fill (4,%s) circle (1pt) node[above] {$%s\\%%$};
\\node[below] at (1,0) {$1$};
\\node[below] at (2,0) {$2$};
\\node[below] at (3,0) {$3$};
\\node[below] at (4,0) {$4$};
\\end{tikzpicture}
\\end{center}''' % (y1, y2, y3, y4, y1, p1, y2, p2, y3, p3, y4, p4))

        noidungcauhoi = ('''Kết quả khảo sát thời gian tự học mỗi tối (đơn vị: giờ) của học sinh hai khối lớp $8$ và lớp $9$ tại một trường THCS được ghi lại như sau:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
Thời gian (giờ) & $[0,5; 1,5)$ & $[1,5; 2,5)$ & $[2,5; 3,5)$ & $[3,5; 4,5)$ \\\\
\\hline
Số HS khối $8$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Số HS khối $9$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
a) Lập bảng tần số ghép nhóm và bảng tần số tương đối ghép nhóm chung cho toàn bộ học sinh của cả hai khối được khảo sát.\\\\
b) Vẽ biểu đồ tần số tương đối ghép nhóm dạng đoạn thẳng biểu diễn bảng thống kê chung thu được ở câu a.'''
                         % (a1, a2, a3, a4, b1, b2, b3, b4))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Cộng tần số tương ứng của hai khối, ta được cỡ mẫu chung $n = %s + %s + %s + %s = %s$ (học sinh).\\\\
Tần số tương đối chung của từng nhóm lần lượt là: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$. Ta có bảng tổng hợp:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
Thời gian (giờ) & $[0,5; 1,5)$ & $[1,5; 2,5)$ & $[2,5; 3,5)$ & $[3,5; 4,5)$ \\\\
\\hline
Giá trị đại diện & $1$ & $2$ & $3$ & $4$ \\\\
\\hline
Tần số chung & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Tần số tương đối & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\item Biểu đồ tần số tương đối ghép nhóm dạng đoạn thẳng:
%s
\\end{enumEX}''' % (c1, c2, c3, c4, n_tot, c1, n_tot, p1, c2, n_tot, p2, c3, n_tot, p3, c4, n_tot, p4, c1, c2, c3, c4, p1, p2, p3, p4, tikz_sol))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

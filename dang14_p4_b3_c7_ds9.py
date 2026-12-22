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


def bt_dang14_p4_b3_c7_ds9(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        def fmt_vn(d):
            s = str(d)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        while True:
            n_tot = random.choice([150, 200, 250, 300])
            step = 100 // math.gcd(n_tot, 100)
            f1 = random.choice([p for p in range(10, 21, step)])
            f2 = random.choice([p for p in range(18, 31, step)])
            f3 = random.choice([p for p in range(30, 46, step)])
            f4 = 100 - (f1 + f2 + f3)
            if 15 <= f4 <= 30:
                break

        m1 = (n_tot * f1) // 100
        m2 = (n_tot * f2) // 100
        m3 = (n_tot * f3) // 100
        m4 = (n_tot * f4) // 100

        def calc_y(fi, li):
            exact = Decimal(fi) / Decimal(li)
            rounded = exact.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            op = '=' if exact == rounded else '\\approx'
            return float(rounded), op, fmt_vn(rounded)

        y1, op1, s1 = calc_y(f1, 10)
        y2, op2, s2 = calc_y(f2, 10)
        y3, op3, s3 = calc_y(f3, 20)
        y4, op4, s4 = calc_y(f4, 30)

        y_top = round(max(y1, y2, y3, y4) + 0.6, 1)

        tikz_sol = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0) -- (7.5,0) node[below] {Quãng đường ($\\text{km}$)};
\\draw[->, line width=1pt] (0,0) -- (0,%s) node[left] {Mật độ ($y_i$)};
\\foreach \\y/\\lbl in {1/1, 2/2, 3/3} {
    \\draw[line width=1pt] (-0.08,\\y) -- (0.08,\\y) node[left=4pt] {$\\lbl$};
}
\\draw[line width=1pt] (0,0) rectangle (1,%s);
\\node[above] at (0.5,%s) {$%s\\%%$};
\\draw[line width=1pt] (1,0) rectangle (2,%s);
\\node[above] at (1.5,%s) {$%s\\%%$};
\\draw[line width=1pt] (2,0) rectangle (4,%s);
\\node[above] at (3.0,%s) {$%s\\%%$};
\\draw[line width=1pt] (4,0) rectangle (7,%s);
\\node[above] at (5.5,%s) {$%s\\%%$};
\\node[below] at (0,0) {$0$};
\\node[below] at (1,0) {$10$};
\\node[below] at (2,0) {$20$};
\\node[below] at (4,0) {$40$};
\\node[below] at (7,0) {$70$};
\\end{tikzpicture}
\\end{center}''' % (y_top, y1, y1, f1, y2, y2, f2, y3, y3, f3, y4, y4, f4))

        noidungcauhoi = ('''Khảo sát quãng đường di chuyển bằng xe máy mỗi ngày (đơn vị: $\\text{km}$) của $%s$ nhân viên giao hàng tại một công ty vận chuyển thu được bảng thống kê với các nhóm có độ dài \\textbf{không bằng nhau}:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
Quãng đường ($\\text{km}$) & $[0; 10)$ & $[10; 20)$ & $[20; 40)$ & $[40; 70)$ \\\\
\\hline
Số nhân viên & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Để vẽ biểu đồ tần số tương đối dạng cột sao cho diện tích mỗi cột chính bằng tần số tương đối của nhóm đó, chiều cao cột được xác định bởi công thức mật độ $y_i = \\dfrac{f_i}{l_i}$ (trong đó $f_i$ là tần số tương đối tính theo $\\%%$, $l_i$ là độ dài nhóm).\\\\
a) Tính tần số tương đối $f_i$ và chiều cao $y_i$ (làm tròn đến hàng phần trăm nếu cần) của từng cột.\\\\
b) Vẽ biểu đồ tần số tương đối dạng cột cho bảng thống kê trên theo đúng tỉ lệ chiều cao $y_i$ và độ rộng đáy $l_i$.'''
                         % (n_tot, m1, m2, m3, m4))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta tính độ dài nhóm $l_i$, tần số tương đối $f_i$ và chiều cao mật độ $y_i = \\dfrac{f_i}{l_i}$ cho từng nhóm:
\\begin{itemize}
\\item Nhóm $[0; 10)$: $l_1 = 10$; $f_1 = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $y_1 = \\dfrac{%s}{10} %s %s$.
\\item Nhóm $[10; 20)$: $l_2 = 10$; $f_2 = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $y_2 = \\dfrac{%s}{10} %s %s$.
\\item Nhóm $[20; 40)$: $l_3 = 20$; $f_3 = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $y_3 = \\dfrac{%s}{20} %s %s$.
\\item Nhóm $[40; 70)$: $l_4 = 30$; $f_4 = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$; $y_4 = \\dfrac{%s}{30} %s %s$.
\\end{itemize}
\\item Biểu đồ tần số tương đối dạng cột với độ dài nhóm không bằng nhau:
%s
\\end{enumEX}''' % (m1, n_tot, f1, f1, op1, s1, m2, n_tot, f2, f2, op2, s2, m3, n_tot, f3, f3, op3, s3, m4, n_tot, f4, f4, op4, s4, tikz_sol))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
